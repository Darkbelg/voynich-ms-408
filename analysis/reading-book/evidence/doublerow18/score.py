from .select import O,table,write
from collections import Counter, defaultdict
from statistics import mean
from math import log2
from itertools import product
from random import Random

def features(word):
    u=word.split()
    return tuple(enumerate((u[0],u[-1],' '.join(u[:2]),' '.join(u[-2:]),word)))
def credit(x):
    return int(x>1e-8)+.5*int(abs(x)<=1e-8)
def train(z):
    totals=Counter()
    leaves=defaultdict(Counter)
    samples=defaultdict(list)
    for t in z:
        if t['panel']=='reserve' or t['shift'] or t['case']=='resume':continue
        samples[t['scan']].append(t)
    for s,rows in samples.items():
        n=Counter(t['case'] for t in rows)
        if not n['start'] or not n['turn']:continue
        for t in rows:
            c=t['case']
            for side in ('left','right'):
                for k in features(t[side]):
                    v=n['start']/n[c]
                    totals[side,c,k]+=v
                    leaves[t['leaf']][side,c,k]+=v
    def score(t):
        own=leaves[t['leaf']]
        def cnt(side,case,k):
            key=side,case,k
            return totals[key]-own[key]
        def support(word,side,c):
            return sum(log2(1+cnt(side,c,k)) for k in features(word))
        def pos(word,side):
            return support(word,side,'start')-support(word,side,'turn')
        a,b=t['left'],t['right']
        a1,b1=pos(a,'left'),pos(b,'right')
        a2,b2=pos(a,'right'),pos(b,'left')
        def pool(word):
            return sum(log2((1+cnt('left','start',k)+cnt('right','start',k))/(1+cnt('left','turn',k)+cnt('right','turn',k))) for k in features(word))
        def order(c):
            return support(a,'left',c)+support(b,'right',c)-support(b,'left',c)-support(a,'right',c)
        def allpos(word,side):
            return sum(log2(1+cnt(side,'start',k)+cnt(side,'turn',k)) for k in features(word))
        return dict(total=a1+b1,one=a1,two=b1,reverse=a2+b2,pooled=pool(a)+pool(b),
                    excess=a1+b1-a2-b2,mark_order=order('start'),turn_order=order('turn'),
                    all_order=allpos(a,'left')+allpos(b,'right')-allpos(b,'left')-allpos(a,'right'))
    return score
def run():
    data=list(table(O/'regions.tsv'))
    for t in data:
        for field in ('scan','shift','leaf','sites','before','length','offset','row','agree','plain','row_packet'):t[field]=int(t[field])
    trained={(m,r):train([a for a in data if a['mode']==m and a['region']==r]) for m in ['book','px'] for r in ['star','other']}
    for t in data:
        t.update({k:round(v,8) for k,v in trained[t['mode'],t['region']](t).items()})
        t['transfer']=round(trained[t['mode'],'other' if t['region']=='star' else 'star'](t)['total'],8)
    write(O/'scores.tsv',data)
    keys='total one two pooled reverse excess transfer'.split()
    controls=defaultdict(list)
    for t in data:controls[t['mode'],t['scan'],t['shift'],t['case']].append(t)
    pairs=[]
    for a in data:
        for other in (['turn','resume'] if a['case']=='start' else ['turn'] if a['case']=='resume' else []):
            for b in controls[a['mode'],a['scan'],a['shift'],other]:
                if a['row']==b['row']:continue
                if abs(a['sites']-b['sites'])>5 or abs(a['length']-b['length'])>2:continue
                d=dict(mode=a['mode'],region=a['region'],shift=a['shift'],panel=a['panel'],scan=a['scan'],folio=a['folio'],leaf=a['leaf'],contrast=a['case']+'-'+other,
                       row=a['row'],other=b['row'],start=a['start'],control=b['start'],first=a['first'],last=a['last'],first2=b['first'],last2=b['last'],
                       a1=a['box'],b1=b['box'],at=a['total'],bt=b['total'],
                       close=int(abs(a['before']-b['before'])<=5 and abs(a['offset']-b['offset'])<=2),
                       agree=a['agree']*b['agree'],plain=a['plain']*b['plain'],packets=int(not a['prior_packet'] and not b['prior_packet']),
                       rows_clear=int(not a['row_packet'] and not b['row_packet']),outside=int(a['decision']!='stop' and b['decision']!='stop'))
                for k in keys:d[k]=credit(a[k]-b[k])
                for k in ('length','sites','offset','before'):d[k]=credit(a[k]-b[k])
                pairs.append(d)
    write(O/'pairs.tsv',pairs)
    by=defaultdict(list)
    for t in pairs:
        for scope in ('all',t['panel']):
            for sample in ['main']+[k for k in ('close','agree','plain','packets','rows_clear','outside') if t[k]]:
                by[t['mode'],t['region'],t['shift'],t['contrast'],scope,sample].append(t)
    def av(group,k):
        cases=defaultdict(list)
        for t in group:cases[t['start']].append(t[k])
        scans=defaultdict(dict)
        for t in group:scans[t['scan']][t['start']]=mean(cases[t['start']])
        return mean([mean(q) for q in cases.values()]),{s:mean(c.values()) for s,c in scans.items()}
    def randtest(group):
        units=Counter()
        for t in group:units[t['leaf']]+=((t['total']-.5)/ct[t['start']])
        net=sum(units.values())
        vals=[abs(v) for v in units.values() if abs(v)>1e-8]
        if len(vals)<=17:
            arr=[0]
            for v in vals:arr=[n+w for n in arr for w in (-v,v)]
        else:
            rng=Random(1703)
            arr=[sum(v*rng.choice((-1,1)) for v in vals) for i in range(10000)]
        return round(sum(abs(v)>=abs(net)-1e-7 for v in arr)/len(arr),6)
    res=[]
    for (mode,reg,shift,contrast,scope,sample),q in sorted(by.items()):
        ct=Counter(t['start'] for t in q)
        a,sc=av(q,'total')
        item=dict(mode=mode,region=reg,shift=shift,contrast=contrast,scope=scope,sample=sample,n=len(ct),pairs=len(q),pages=len(sc),
              credit=round(a,4),page=round(mean(sc.values()),4),win=sum(x>.5 for x in sc.values()),lose=sum(x<.5 for x in sc.values()),
              p=randtest(q) if sample=='main' and shift==0 else '')
        for k in keys[1:]+['length','sites','offset','before']:item[k]=round(av(q,k)[0],4)
        res.append(item)
    write(O/'summary.tsv',res)
    by=defaultdict(list)
    for t in data:
        if t['left']==t['right']:continue
        for scope in ('all',t['panel']):
            for sample in ['main']+(['equal'] if len(t['left'].split())==len(t['right'].split()) else []):
                by[t['mode'],t['region'],t['shift'],t['case'],scope,sample].append(t)
    order=[]
    for (m,r,s,c,p,a),q in sorted(by.items()):
        item=dict(mode=m,region=r,shift=s,case=c,scope=p,sample=a,n=len(q),pages=len(set(t['scan'] for t in q)))
        for k in ('mark_order','turn_order','all_order','excess'):
            item[k]=sum(credit(t[k]) for t in q)
        order.append(item)
    write(O/'order.tsv',order)
if __name__=='__main__':run()

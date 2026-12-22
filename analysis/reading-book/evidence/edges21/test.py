"""Estimate complete group probabilities, from last site backwards through STOP."""
from collections import Counter, defaultdict
from itertools import combinations
from math import log2
from random import Random
from statistics import mean
from .data import edition, rows, cases, OUT, STAR, HELD, leaf, write
from ..twosides19.test import ci

STOP='*'
def contexts(x,prefix):
    h=prefix[-2:]
    yield ('all',min(2,len(prefix))),1
    yield ('site',min(2,len(prefix)),prefix[-1:]),10
    yield ('two',h),10
    if len(prefix)>=3:yield ('three',prefix[-3:]),8
    yield ('length',len(prefix),h),15
    yield ('role',x.role,h),20
    if x.role in ('ordinary','star'):
        room=x.info['room']
        yield ('room',min(4,max(0,room//100)),h),20
    yield ('left',x.left[-1],h),40
    yield ('more',x.left[-2:],h),30

def other(role,h,b):
    yield (role,'right1',h,b[0]),80
    yield (role,'right2',h,b[:2]),40
    yield (role,'whole',h,b),30

def beyond(role,h,b):
    yield (role,'second',h,b[1]),80
    yield (role,'remainder',h,b[1:]),40

def events(a):
    w=a[::-1]
    for j in range(len(w)):
        yield w[:j],w[j]
    if len(w)<8:yield w,STOP

def train(data):
    counts=defaultdict(Counter)
    w=Counter()
    for x in data:
        if leaf(x.s) in HELD:continue
        for k in (0,leaf(x.s)):
            w[k,x.a]+=1
            for prefix,y in events(x.a):
                h=prefix[-2:]
                for features in (contexts(x,prefix),other(x.role,h,x.b),beyond(x.role,h,x.b)):
                    for key,_ in features:
                        c=counts[k,key]
                        c[y]+=1
                        c[None]+=1
    return counts,w

def forecast(data,control=False):
    # Fixed outcome alphabet. The inventory includes no test frequencies.
    symbols={a for x in data for a in x.a}
    counts,w=train(data)
    empty=Counter()
    pools={}
    rng=Random(183043049)
    byclass=defaultdict(list)
    for x in data:
        if leaf(x.s) not in HELD:byclass[x.role].append(x)
    for k in sorted({leaf(x.s) for x in data}):
        for role,choices in byclass.items():
            z=[x.b for x in choices if leaf(x.s)!=k]
            if role=='inside':z=rng.sample(z,48)
            pools[k,role]=Counter(z)
    byscan=defaultdict(list)
    for x in data:
        if x.role!='inside':byscan[x.s,x.role].append(x)
    for x in data:
        if control and x.role=='inside':continue
        k=leaf(x.s)
        base=[]
        def update(p,keys,y):
            for key,alpha in keys:
                allc=counts.get((0,key),empty)
                sub=counts.get((k,key),empty)
                n=allc[None]-sub[None]
                p=(allc[y]-sub[y]+alpha*p)/(n+alpha)
            return p
        for prefix,y in events(x.a):
            h=prefix[-2:]
            # STOP disallowed before two sites. The initial prior and all later
            # counts must have the same support for this constraint.
            initial=1/(len(symbols)+(len(prefix)>=2))
            p=update(initial,contexts(x,prefix),y)
            base.append((h,y,p))
        def evaluate(b,mode='extra'):
            role='inside' if mode=='transfer' else x.role
            total=0.
            for j,(h,site,p) in enumerate(base):
                if mode=='beyond' and not j:continue
                keys=(beyond if mode=='beyond' else other)(role,h,b)
                q=update(p,keys,site)
                total+=log2(q/p)
            return total
        # Hide the opening by mixing the same model over openings in the training
        # bank. Average complete-group probabilities, not individual log scores.
        def marginal(mode):
            pool=pools[k,x.role]
            return log2(sum(n*2**evaluate(b,mode) for b,n in pool.items())/pool.total())
        x.raw=sum(log2(t[2]) for t in base)
        x.blind=marginal('extra')
        x.baseline=x.raw+x.blind
        x.extra=evaluate(x.b)-x.blind
        if control:continue
        x.beyond=evaluate(x.b,'beyond')-marginal('beyond')
        x.transfer=x.extra if x.role=='inside' else evaluate(x.b,'transfer')-marginal('transfer')
        x.freq=w[0,x.a]-w[k,x.a]
        x.other={z.info['cut']:evaluate(z.b)-x.blind for z in byscan[x.s,x.role]
                 if abs(z.info['row']-x.info['row'])>1 and x.b!=z.b}
        x.info.update(train=x.freq,raw=x.raw,base=x.baseline,extra=x.extra,beyond=x.beyond,transfer=x.transfer)

def summarise(rule,sample,cases):
    out=[]
    for metric in ('extra','beyond','transfer'):
        scans=defaultdict(lambda:defaultdict(list))
        for x in cases:
            scans[x.role][x.s].append(x)
        for a,b in [('inside',None),('ordinary',None),('star',None),('ordinary','star')]:
            used=sorted(scans[a] if b is None else scans[a].keys() & scans[b].keys())
            if not used:continue
            groups=[scans[a][s] for s in used]
            def score(v):return mean(getattr(x,metric) for x in v)
            vals={s:score(scans[a][s])-(score(scans[b][s]) if b else 0) for s in used}
            low,high=ci(vals)
            out.append(dict(rule=rule,sample=sample,arm=metric,role=a if not b else 'difference',
                      scans=len(used),leaves=len({leaf(s) for s in used}),n=sum(map(len,groups)),
                      stars=sum(len(scans[b][s]) for s in used) if b else '',
                      base=mean(mean(x.baseline for x in v) for v in groups) if not b and metric=='extra' else '',
                      delta=mean(vals.values()),low=low,high=high,
                      wins=sum(getattr(x,metric)>0 for v in groups for x in v) if not b else '',
                      losses=sum(getattr(x,metric)<0 for v in groups for x in v) if not b else ''))
    return out

def swaps(rule,data):
    comparisons=[]
    for x,y in combinations([x for x in data if x.role!='inside'],2):
        if x.s!=y.s or x.role!=y.role or x.a==y.a or y.info['cut'] not in x.other:continue
        xoff=x.other[y.info['cut']]
        yoff=y.other[x.info['cut']]
        comparisons.append(dict(rule=rule,scan=x.s,role=x.role,cut1=x.info['cut'],cut2=y.info['cut'],
            room=abs(x.info['room']-y.info['room']),same_last=int(x.a[-1]==y.a[-1]),same_first=int(x.b[0]==y.b[0]),
            gain1=x.extra,gain2=y.extra,wrong1=xoff,wrong2=yoff,delta=(x.extra+y.extra-xoff-yoff)/2))
    write(OUT/(rule+'-swaps.tsv'),comparisons)
    out=[]
    for sample,pred in [('all',lambda z:True),('100px',lambda z:z['room']<=100),('same_last',lambda z:z['same_last']),
                        ('same_first',lambda z:z['same_first']),('both',lambda z:z['same_first'] and z['same_last'])]:
        for role in ('ordinary','star'):
            g=defaultdict(list)
            for z in comparisons:
                if z['role']==role and pred(z):g[z['scan']].append(z['delta'])
            if not g:continue
            vals={s:mean(group) for s,group in g.items()}
            rates={s:mean(.5 if abs(x)<1e-10 else int(x>0) for x in v) for s,v in g.items()}
            low,high=ci(vals)
            out.append(dict(rule=rule,sample=sample,role=role,scans=len(g),leaves=len({leaf(s) for s in g}),
                            pairs=sum(map(len,g.values())),bits=mean(vals.values()),low=low,high=high,win=mean(rates.values())))
    return out

def main():
    ps=edition()
    rr=rows(ps)
    byrule={}
    scores=[]
    controls=[]
    for rule in ('book','px'):
        data=[x for x in cases(ps,rr,rule) if min(len(x.a),len(x.b))>=2]
        byrule[rule]=data
        forecast(data)
        controls.extend(swaps(rule,data))
        write(OUT/(rule+'-turns.tsv'),[x.info for x in data if x.role!='inside'])
        write(OUT/(rule+'-inside.tsv'),[x.info for x in data if x.role=='inside'])
    matched=set.intersection(*[{(x.s,x.info['inks']) for x in data if x.role!='inside'} for data in byrule.values()])
    for rule,data in byrule.items():
        for sample,pred in [('all',lambda x:True),('rare',lambda x:x.freq<10),('frequent',lambda x:x.freq>=10),
                ('samecuts',lambda x:(x.s,x.info['inks']) in matched),
                ('shortroom',lambda x:x.role!='inside' and x.info['room']<=250)]:
            scores.extend(summarise(rule,sample,[x for x in data if pred(x)]))
    write(OUT/'scores.tsv',scores)
    write(OUT/'controls.tsv',controls)
if __name__=='__main__':main()

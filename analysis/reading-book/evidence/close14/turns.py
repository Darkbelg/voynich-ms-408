"""Edition 13. Match turn endings to interior cuts with the same spelling up to the choice."""
import sys
from pathlib import Path
from collections import Counter, defaultdict
from statistics import mean
from math import prod
from hashlib import sha256
OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(OUT.parents[1]))
from evidence.model import HERE,book,write,fold,trans
from evidence.hidden.predict import valid,box,gap
DIGEST='55fb913b489712e6956bf0d9dd111ae6d41eb34f20a102d0d8e730153b3658dd'

def edition():
    if sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()==DIGEST:
        return book()
    from evidence.carry.previous import pages
    return pages('edition13')

def cases(ps,rs,mode):
    for r in rs:
        p=ps[r.s-1]
        e=p['evidence']
        start=0
        for i,a in enumerate(r.sites):
            end=i==len(r.sites)-1
            if end:
                role=('stop' if r.end else 'wrap') if trans(r) and r.next.n not in p.get('detachedRows',[]) else 'edge'
            else:
                if not (e[a.idx][0]=='space' if mode!='recorded' else a.reason in ('possible','clear')):continue
                role='inside'
            if end and role!='edge':
                assert (e[a.idx][0]=='stop')==r.end
            j,start=start,i+1
            u=r.sites[j:i+1]
            if len(u)<3 or not all(v.codes and v.seg==a.seg for v in u):continue
            if (j and r.sites[j-1].seg!=a.seg) or (not end and r.sites[i+1].seg!=a.seg):continue
            if a.codes!=(75,) or u[-2].codes not in ((296,),(64,)):continue
            if mode=='closed' and any(e[v.idx][1]=='open' for v in u[:-1]):continue
            prefix=tuple(v.codes for v in u[:-2])
            L=len(u)
            family=('triangle' if prefix==((1,),(87,),(3,),(296,)) else
                    'ring' if prefix==((87,),(54,),(3,),(296,)) else
                    'cup' if prefix[-1]==(296,) else 'other')
            gaps=[gap(x,y) for x,y in zip(u,u[1:])]
            tagged=' '.join('+'.join(m[2] or m[1] for m in v.ms) for v in u)
            yield dict(scan=r.s,fold=fold(r.s),folio=p['label'],row=r.n,first=u[0].ink,
                       target=u[-2].ink,last=a.ink,box=box(u),role=role,family=family,
                       length=L,loop=int(u[-2].codes==(64,)),prefix=prefix,tags=tagged,
                       outside=gap(a,r.sites[i+1]) if not end else '',
                       prior=gaps[-3] if L>=4 else '',gaps=' '.join(map(str,gaps)),
                       local=str(HERE.parents[2]/p['source']),yale=p['yale'],grade=e[a.idx][1])

def key(a):
    return a['length'],a['prefix'][-1]

def predict(data):
    training=defaultdict(Counter)
    matches=defaultdict(list)
    for a in data:
        if a['role']!='inside':continue
        matches[a['scan'],key(a)].append(a)
        if a['fold']:
            for f in range(7):
                if f!=a['fold']:
                    for k in (None,key(a),a['prefix']):
                        training[f,k][a['loop']]+=1
    for a in data:
        if a['role'] not in ('stop','wrap'):continue
        f=a['fold']
        pr=.5
        for k in (None,key(a),a['prefix']):
            c=training[f,k]
            pr=(c[1]+10*pr)/(c.total()+10)
        # Compare actual role to a fixed prediction. No held inputs affect fitting.
        a['internalProb']=pr
        a['otherRows']=[x for x in matches[a['scan'],key(a)] if x['row']!=a['row']]
        a['exact']=[x for x in a['otherRows'] if x['prefix']==a['prefix']]
        a['spacing']=[x for x in a['exact'] if a['prior']!='' and abs(x['prior']-a['prior'])<=5]
        a['wide']=[x for x in a['exact'] if 20<=x['outside']<=150]
        a['tagged']=[x for x in a['exact'] if x['tags'].split()[:-2]==a['tags'].split()[:-2]]
        yield a

def r3(x):
    return round(x,3)
def summary(turns,mode):
    for sample in ['dev','reserve','all']:
        for group in ['triangle','ring','cup','other']:
            for role in ['stop','wrap']:
                rows=[a for a in turns if a['family']==group and a['role']==role and
                      (sample=='all' or (sample=='dev')==bool(a['fold']))]
                if not rows:continue
                for m in ['unmatched','otherRows','exact','spacing','wide','tagged']:
                    x=[a for a in rows if m=='unmatched' or a[m]]
                    if not x:continue
                    z=dict(mode=mode,sample=sample,group=group,role=role,match=m,sites=len(x),
                           scans=len({a['scan'] for a in x}),loops=sum(a['loop'] for a in x),
                           loopRate=r3(mean(a['loop'] for a in x)),controls='',difference='',perScan='',
                           guessFromInside=sum((a['internalProb']>.5)==a['loop'] for a in x),
                           guessFromRole=sum((role=='wrap')==a['loop'] for a in x))
                    if m!='unmatched':
                        d=defaultdict(list)
                        ctrl=[]
                        for a in x:
                            p=mean(b['loop'] for b in a[m])
                            ctrl.append(p)
                            d[a['scan']].append(a['loop']-p)
                        z.update(controls=r3(mean(ctrl)),difference=r3(mean(a['loop'] for a in x)-mean(ctrl)),
                                 perScan=r3(mean(mean(v) for v in d.values())))
                    yield z

def contrasts(turns,mode):
    for a in turns:
        if a['role']!='stop':continue
        for b in turns:
            if b['role']!='wrap' or (a['scan'],a['prefix'])!=(b['scan'],b['prefix']):continue
            yield dict(mode=mode,scan=a['scan'],fold=a['fold'],folio=a['folio'],family=a['family'],
                       stopRow=a['row'],stopFirst=a['first'],stopLast=a['last'],stopBox=a['box'],
                       stopTags=a['tags'],stopGaps=a['gaps'],wrapRow=b['row'],wrapFirst=b['first'],
                       wrapLast=b['last'],wrapBox=b['box'],wrapTags=b['tags'],wrapGaps=b['gaps'],
                       delta=b['loop']-a['loop'],local=a['local'],yale=a['yale'],
                       stopGrade=a['grade'],wrapGrade=b['grade'])

def main():
    ps=edition()
    rs=valid(ps)
    scores=[]
    pairs=[]
    detail=[]
    for mode in ('trial','recorded','closed'):
        data=list(cases(ps,rs,mode))
        turns=list(predict(data))
        scores.extend(summary(turns,mode))
        pairs.extend(contrasts(turns,mode))
        stops=[a for a in turns if a['family']=='triangle' and a['role']=='stop']
        assert len(stops)==len(set(a['scan'] for a in stops))
        print(mode, 'all cup chance under within-set exchange',
              prod(mean(1-b['loop'] for b in a['exact']+[a]) for a in stops))
        for a in turns:
            if a['family'] not in ('triangle','ring'):continue
            rec=dict(mode=mode,**{k:v for k,v in a.items() if not isinstance(v,(list,tuple))})
            rec['internalProb']=r3(rec['internalProb'])
            for k in ('exact','spacing'):
                rec[k]=' '.join(str(x['target']) for x in a[k])
                rec[k+'Loops']=sum(x['loop'] for x in a[k])
            detail.append(rec)
    write(OUT/'pairs.tsv',pairs)
    write(OUT/'scores.tsv',scores)
    write(OUT/'sixes.tsv',detail)

if __name__=='__main__':main()

"""Exploratory sensitivity to sparse continuations after the planned five-count test."""
from .collect import OUT, table, write
from .predict import trials, train
from collections import defaultdict, Counter
from math import log2

def logs(c,x,y,alpha):
    p=1/4096
    v=[]
    for n in range(3):
        g=c[x[2-n:]]
        a=alpha if n else 5
        p=(g[y]+a*p)/(g.total()+a)
        v.append(log2(p))
    return v

def tune(u,b,grid):
    # Keep both the outer and inner withheld bands out of each fit.
    w=[r for r in u if r[0]['band'] not in (b,'0')]
    sums=[Counter(),Counter(),Counter()]
    for d in sorted({t['band'] for t,x,y in w}):
        c=train(w,d)
        for t,x,y in w:
            if t['band']!=d:continue
            for a in grid:
                for k,v in enumerate(logs(c,x,y,a)):
                    sums[k][a]+=v
    return [max(grid,key=s.get) for s in sums]

def fitted(data,pos):
    u,_,fits=trials(data,pos,0,2)
    result=[]
    for band,c in fits.items():
        params=tune(u,band,(5,25,125,625,3125,10**9))
        for t,x,y in u:
            if t['band']!=band:continue
            scores=[logs(c,x,y,a)[k] for k,a in enumerate(params)]
            candidates=sorted(c[()])
            predictions=[max(candidates,key=lambda v:logs(c,x,v,a)[k]) for k,a in enumerate(params)]
            result.append(dict(bar=t['bar'],pos=pos,band=band,long=t['long'],alpha1=params[1],alpha2=params[2],
                               **{f'hit{k}':int(predictions[k]==y) for k in range(3)},
                               **{f'bits{k}':scores[k] for k in range(3)}))
    return result

if __name__=='__main__':
    data=list(table(OUT/'cases.tsv'))
    summary=[]; allscores=[]
    for pos in (2,3,4):
        results=fitted(data,pos)
        allscores.extend(results)
        for cohort in ('all','reserve','long','other'):
            u=[t for t in results if cohort=='all' or cohort=='reserve' and t['band']=='0'
               or cohort=='long' and t['long']=='1' or cohort=='other' and t['long']=='0']
            summary.append(dict(pos=pos,cohort=cohort,n=len(u),
                                **{f'hit{k}':sum(t[f'hit{k}'] for t in u) for k in range(3)},
                                **{f'gain{k}':round(sum(t[f'bits{k}']-t['bits0'] for t in u),4) for k in (1,2)}))
    write(OUT/'sensitivity.tsv',summary)
    write(OUT/'tuned.tsv',allscores)

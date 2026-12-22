from .extract import *
from math import log2
from itertools import combinations
from functools import lru_cache
from statistics import mean

METHODS=['freq','role','neighbor','joint','across','blind']
def fs(a):
    s=a.split()
    return s[0],s[-1],text(s[:2]),text(s[-2:]),a
def ends(a):return fs(a)[:2]
def fit(train):
    c=defaultdict(Counter)
    spell=defaultdict(set)
    occ=defaultdict(list)
    for t in train:
        a,b,r=t['A'],t['B'],t['kind']
        n=len(b.split())
        spell[n,b].add(int(t['width']))
        occ[a,b].append(t)
        for q in (r,'all'):
            c[q,n][b]+=1
            c[q,'tips',ends(a)][ends(b)]+=1
            for i,f in enumerate(fs(a)):c[q,n,i,f][b]+=1
    totals={k:ct.total() for k,ct in c.items()}
    @lru_cache(1024)
    def candidates(n,w):
        return [v for v in c['all',n] if any(abs(x-w)<=15 for x in spell[n,v])]
    def functions(t):
        a,b,r=t['A'],t['B'],t['kind']
        n=len(b.split())
        def dist(k):
            d=c[k]
            return lambda h,v:(d.get(v,0)+20*h)/(20+totals.get(k,0))
        allf=[dist(('all',n,i,f)) for i,f in enumerate(fs(a))]
        local=[dist((r,n,i,f)) for i,f in enumerate(fs(a))]
        prior=dist((r,n))
        pooled=c['all',n]
        total=totals['all',n]
        def score(v):
            f=pooled.get(v,0)/total
            q=prior(f,v)
            m=[g(q,v) for g in local]
            return f,q,m[1],sum(m)/5,sum(g(q,v) for g in allf)/5,sum(g(f,v) for g in allf)/5
        return score
    def predict(t):
        a,b,r=t['A'],t['B'],t['kind']
        n=len(b.split())
        score=functions(t)
        pool={v:score(v) for v in candidates(n,int(t['width']))}
        for supplied in (0,1):
            if supplied:pool={v:p for v,p in pool.items() if v.split()[0]==b.split()[0]}
            z=dict(t,known=supplied,candidates=len(pool),available=int(b in pool),knownB=int(b in c['all',n]),
                exact=len(occ[a,b]),exact_role=c[r,n,4,a][b],ends=c['all','tips',ends(a)][ends(b)],ends_role=c[r,'tips',ends(a)][ends(b)],
                matches=text(str(v['first']) for v in occ[a,b]))
            for i,name in enumerate(METHODS):
                top=max((p[i] for p in pool.values()),default=0)
                wins=[v for v,p in pool.items() if p[i]>=top-1e-14]
                z[name]=int(b in wins)/max(1,len(wins))
                z[name+'_log']=log2(pool[b][i]/sum(p[i] for p in pool.values())) if b in pool else ''
                z[name+'_guess']='|'.join(wins)
            yield z
    return functions,predict

@lru_cache(20000)
def overlap(a,b):
    return (Counter(a.split())&Counter(b.split())).total()
def exchange(rows,func):
    d=defaultdict(list)
    for t in rows:
        if t['known'] or not t['knownB']:continue
        d[t['scan'],t['kind'],len(t['B'].split())].append(t)
    for (s,r,n),pairs in d.items():
        for x,y in combinations(pairs,2):
            u,v,a,b=x['A'],x['B'],y['A'],y['B']
            if u==a or v==b:continue
            z=dict(mode=x['mode'],scan=s,kind=r,band=x['band'],first=x['first'],second=y['first'],n=n,
                same=int(v.split()[0]==b.split()[0]),width=int(abs(int(x['width'])-int(y['width']))<=15),
                echo=int(u in (v,b) or a in (v,b)),sameA=int(len(u.split())==len(a.split())),
                overlap=overlap(u,v)+overlap(a,b)-overlap(u,b)-overlap(a,v))
            f,g=func(x),func(y)
            for name,p,q,h,j in zip(METHODS,f(v),f(b),g(b),g(v)):
                z[name]=round(log2((p*h)/(q*j)),10)
            assert z['freq']==z['role']==0
            yield z
def main():
 for mode in ('book','px'):
    d=list(table(O/(mode+'.tsv')))
    pred,swaps=[],[]
    for fold in range(7):
        good=[t for t in d if int(t['band']) not in {fold,0}]
        test=[t for t in d if int(t['band'])==fold and t['kind']!='inner']
        functions,predict=fit(good)
        local=[z for t in test for z in predict(t)]
        pred+=local
        swaps+=list(exchange(local,functions))
    write(O/(mode+'-trials.tsv'),pred)
    write(O/(mode+'-pairs.tsv'),swaps)
    print(mode,len(pred),len(swaps))
if __name__=='__main__':main()

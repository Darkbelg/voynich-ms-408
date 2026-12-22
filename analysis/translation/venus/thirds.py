"""Two historical systems on the same book rings. See thirds.md."""
from common import *
from functools import lru_cache
import math
tables={'xii':['Mars Sun Jupiter','Venus Mercury Saturn','Mercury Venus Saturn','Moon Mars Jupiter',
   'Sun Jupiter Mars','Mercury Saturn Venus','Venus Saturn Mercury','Mars Jupiter Moon','Jupiter Mars Sun',
   'Jupiter Moon Mars'],
   'xi':[string(P[(3*Z.index(k)+i)%7] for i in range(3)) for k in signs]}
places={name:{p:tuple((k,i) for k,row in zip(signs,table) for i,w in enumerate(row.split()) if w==p) for p in P} for name,table in tables.items()}
layouts=list(permutations((1,2,3)))+[(0,0,0)]
def name(a):return ''.join(map(str,a))
def fits(places,layout):
    return tuple((k,layout[i]) for k,i in places)
def position(ks):return ' '.join(k+str(b) for k,b in ks)
def getwords(ll,mode,strict):
    yield from (u for u in runs(ll,mode,strict,lower=2,lo=3,hi=6) if clean(u))
def assemble(bands,t,mode,strict):
    data={**bands,**{(k,0):t[k] for k in signs}}
    names=defaultdict(set);fixed=defaultdict(set)
    ink=defaultdict(list)
    for k,ll in data.items():
        for u in getwords(ll,mode,strict):
            w=seq(u,strict)
            names[k].add(w)
            if k[1]: ink[w].append((k,u))
        if mode!='line':
            for l in ll:
                v=list(units([l],mode))
                for a,b in zip(v,v[1:]):
                    if len(b)>=2 and clean(a+b): fixed[k].add(seq(a,strict))
    return names,fixed,ink
def rank(codes):
    # reverse index. A candidate is a bit. Candidates present in x or more positions
    # are found by accumulating intersections with the current position.
    freq=Counter(w for (k,b),ws in codes.items() if b for w in ws)
    words=sorted(freq,key=lambda w:(freq[w],w))
    ids={w:1<<i for i,w in enumerate(words)}
    mask={k:sum(ids[w] for w in ws) for k,ws in codes.items()}
    def best(ks):
        at=[-1]+[0]*len(ks)
        maximum=0
        for k in ks:
            b=mask[k]
            for i in range(maximum+1,0,-1):
                at[i]|=at[i-1]&b
            maximum+=bool(at[maximum+1])
        ix=at[maximum]
        w=words[(ix&-ix).bit_length()-1]
        return (maximum,-freq[w]),w,ix.bit_count()
    return best
def main():
    h,t,bands,_=data()
    modes=list(product(['index','trial','line'],[1,0]))
    rng=Random(673067)
    swaps=[dict(zip(signs,rng.sample(signs,10))) for _ in range(1000)]
    summary=[];checks=[];formula=[];compare=[];sites=[];direct=[]
    for mode,strict in modes:
        meta=dict(unit=mode,strict=strict)
        names,fixed,ink=assemble(bands,t,mode,strict)
        best=rank(names)
        sel=set()
        herbs={a:keys(t[a],mode,strict,lower=2,lo=3,hi=6) for ll in plants_for.values() for a in ll}
        for layout in layouts:
            full=[(k,b) for k in signs for b in layout]
            if mode!='line':
                for scope,ks in [('all',full),('first',[(k,layout[0]) for k in signs])]:
                    c=Counter(w for k in ks for w in fixed[k])
                    mx=max(c.values())
                    formula.append(dict(**meta,layout=name(layout),scope=scope,needed=len(ks),best=mx,
                        codes='|'.join(sorted(string(w) for w,f in c.items() if f==mx))))
            for system,sets in places.items():
                for p,pl in sets.items():
                    ks=fits(pl,layout)
                    (n,neg),w,count=best(ks)
                    sel.add(w)
                    pool=set.intersection(*(names[k] for k in ks))
                    a=plants_for.get(p,[])
                    cross=pool.intersection(*(herbs[k] for k in a)) if a else set()
                    row=dict(**meta,system=system,layout=name(layout),planet=p,expected=position(ks),
                        required=len(ks),best=n,places=-neg,ties=count,example=string(w),
                        where=position(k for k in ks if w in names[k]),complete=len(pool),all_codes='|'.join(sorted(map(string,pool))),
                        with_plants=len(cross) if a else '',shared='|'.join(sorted(map(string,cross))))
                    sel.update(pool)
                    summary.append(row)
                    if p in ['Mercury','Venus']:
                        for label,q in [('vervain','G87 G7a G2 G87 G54'),('shared','G2 G87 G63')]:
                            x=tuple(q.split()) if strict else tuple(q.replace('7a','7').split())
                            direct.append(dict(**meta,system=system,layout=name(layout),planet=p,query=label,
                              expected=position(ks),matches=position(k for k in ks if x in names[k])))
        for w in sorted(sel):
            for (k,b),u in ink[w]:
                sites.append(dict(**meta,codes=string(w),sign=k,band=b,**location(u)))
        for loose in (False,True):
            ls=layouts[-1:] if loose else layouts[:-1]
            tests=[fits(pl,layout) for sets in places.values() for pl in sets.values() for layout in ls]
            def score(perm):
                return max(best([(perm[k],b) for k,b in keys])[0] for keys in tests)
            actual=score({k:k for k in signs})
            other=[score(r) for r in swaps]
            compare.append(dict(**meta,bands='any' if loose else 'fixed',points=actual[0],places=-actual[1],trials=len(other),
                as_high=sum(k>=actual for k in other),histogram=string(str(k)+'/'+str(v) for k,v in sorted(Counter(n for n,neg in other).items()))))
            checks.extend(dict(**meta,bands='any' if loose else 'fixed',draw=i,order=string(swaps[i].values()),points=n,places=-neg) for i,(n,neg) in enumerate(other))
    for f,items in [('thirds',summary),('preceding',formula),('thirds-summary',compare),('thirds-controls',checks),
                    ('thirds-ink',sites),('thirds-predictions',direct)]:
        save(D/(f+'.tsv'),items)
if __name__=='__main__':main()

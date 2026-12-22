"""Plant pair comparisons and nearest control pairs. Whole G13."""
from corpus import *
from math import log,sqrt
from itertools import product
from random import Random
pairs=[(10,89),(89,121),(10,121),(4,40),(48,91),(49,122),(9,114),(2,37),(43,112),
       (3,10),(3,89),(3,121),(90,48),(90,91),(72,10),(72,89),(72,121),
       (119,103),(53,59),(47,86),(29,49),(29,122),(29,46),(46,49),(46,122)]
def pos(i): return 'H%03d'%i
def selector(H):
    cnt={k:Counter(m.base for l in ls for m in l) for k,ls in H.items()}
    def dist(a,b):
        x,y=cnt[a],cnt[b]
        u,v=sum(x.values()),sum(y.values())
        return abs(log(u/v)) + 2*sqrt(sum((sqrt(x[g]/u)-sqrt(y[g]/v))**2 for g in x.keys()|y.keys()))
    return {k:sorted((b for b in H if b!=k),key=lambda b:(dist(k,b),b)) for k in H}
def compare(H,dr):
    near=selector(H)
    for pairno,(i,j) in enumerate(pairs):
        a,b=pos(i),pos(j)
        def eligible(k):
            return dr[k]['plant'] not in {dr[a]['plant'],dr[b]['plant']} if 'plant' in dr[k] else True
        def pool(x):
            return [k for k in near[x] if eligible(k) and dr[k]['scan'] not in (dr[a]['scan'],dr[b]['scan'])
                    and k not in ('H051','H079','H083','H087','H120')][:12]
        controls=[(x,y) for x,y in product(pool(a),pool(b)) if dr[x]['scan']!=dr[y]['scan']
                  and dr[x].get('plant',x)!=dr[y].get('plant',y)]
        yield pairno,a,b,controls

def matches(H,dr):
    plan=list(compare(H,dr))
    save('controls.tsv',({'a':a,'b':b,'x':x,'y':y} for _,a,b,c in plan for x,y in c))
    for mode in ('index','trial','line'):
        for strict in (True,False):
            d={k:candidates(ll,mode,strict) for k,ll in H.items()}
            freq=Counter(q for k,v in d.items() if k not in ('H051','H079','H083','H087','H120') for q in v)
            def stats(a,b):
                shared=d[a].keys() & d[b].keys()
                q=min(shared,key=lambda q:(freq[q],-len(q),q),default=())
                return (len(shared),min((freq[t] for t in shared),default=130),max(map(len,shared),default=0),q)
            for i,a,b,c in plan:
                n,r,l,q=stats(a,b)
                ctrl=[stats(x,y) for x,y in c]
                yield dict(a=a,b=b,comparison='repeat' if i<8 else 'family' if i==8 else 'other',mode=mode,strict=int(strict),
                    shared=n,rarest_pages=r if n else '',longest=l,matched=len(ctrl),as_many=sum(z[0]>=n for z in ctrl),
                    as_rare=sum(z[1]<=r for z in ctrl),as_long=sum(z[2]>=l for z in ctrl),
                    best=' '.join(q),ink_a=' / '.join(map(addr,d[a].get(q,[]))),ink_b=' / '.join(map(addr,d[b].get(q,[]))))

def transfer(pp,H,dr):
    near=selector(H)
    def pool(k):
        return [x for x in near[k] if dr[x]['scan'] not in ('13','88','164','6','74') and
                x not in ('H051','H079','H083','H087','H120')][:12]
    rng=list(product(*map(pool,('H010','H089','H121'))))
    ctrls=[(x,y,z) for x,y,z in rng if len({dr[k]['scan'] for k in (x,y,z)})==3 and
           len({dr[k].get('plant',k) for k in (x,y,z)})==3]
    for mode in ('index','trial','line'):
        for strict in (True,False):
            d={k:candidates(ll,mode,strict) for k,ll in H.items()}
            poolkeys=[k for k in d if k not in ('H051','H079','H083','H087','H120','H003','H072')]
            freq=Counter(q for k in poolkeys for q in d[k])
            for a,b,c in [('H010','H089','H121')]+ctrls:
                shared=d[a].keys() & d[b].keys()
                skip=[k for k in poolkeys if dr[k]['scan']==dr[c]['scan'] or k==a or k==b]
                def count(q):
                    return freq[q]-sum(q in d[k] for k in skip)
                q=min(shared,key=lambda q:(count(q),-len(q),q),default=())
                yield dict(a=a,b=b,reserve=c,mode=mode,strict=int(strict),candidate=' '.join(q),
                           other=count(q) if q else '',success=int(q in d[c]))
if __name__=='__main__':
    dr=plants()
    pp=pages()
    h=herbal(pp,dr)
    save('pairs.tsv',matches(h,dr))
    save('triples.tsv',transfer(pp,h,dr))

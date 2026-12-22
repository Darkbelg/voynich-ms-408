"""Adjacency with fixed book groups. Each zodiac band is one closed circuit."""
from trace import *
from math import comb
from fractions import Fraction
from itertools import combinations
def eligible(v,w):
    return index[v]['use'] and index[w]['use'] and index[v]['p']==index[w]['p']
def adjacent():
    for ws in segments.values():
        for w,v in zip(ws,ws[1:]):
            if w not in inband and v not in inband and eligible(w,v):yield w,v
    for ws in bands.values():
        for w,v in zip(ws,ws[1:]+ws[:1]):
            if eligible(w,v):yield w,v
pairs=list(adjacent())
def one(x,y):
    return 99 if len(x)!=len(y) else sum(a!=b for a,b in zip(x,y))
def strong(w):
    return 'possible' not in index[w]['before']+index[w]['after']
def exactpair(w,v):
    return index[w]['k']==A and index[v]['k']==B
def record(w,v):
    record=describe('ring' if w in inband else 'segment',tokens([w,v]))
    a,b=index[w]['k'],index[v]['k']
    direct=one(a,A)+one(b,B);rev=one(a,B)+one(b,A)
    return dict(**record,order='out' if direct<rev else 'in',changes=min(direct,rev),firm=int(strong(w) and strong(v)),band=inband.get(w,('',''))[1])
found=[]
for w,v in pairs:
    if sorted([len(index[w]['k']),len(index[v]['k'])])!=[5,6]:continue
    z=record(w,v)
    if z['changes']<=1:found.append(z)
if not before:save('return/whole-pairs.tsv',found)
print('whole',len(pairs),len(found))
for z in found:print(z['panel'],z['runs'],z['indexed'],z['firm'],z['band'])
# Each target slot is next to at least one A. Compare candidate locations to others of the same length.
neighbors=defaultdict(set)
for w,v in pairs:
    if index[w]['k']==A:neighbors[v].add(w)
    if index[v]['k']==A:neighbors[w].add(v)
def distribution(sets):
    dist={0:Fraction(1)}
    for xs in sets:
        n=len(xs);m=sum(one(index[w]['k'],B)<=1 for w in xs);h=sum(w in neighbors for w in xs)
        if not m or not h:continue
        probs={k:Fraction(comb(h,k)*comb(n-h,m-k),comb(n,m)) for k in range(min(m,h)+1)}
        out=defaultdict(Fraction)
        for a,p in dist.items():
            for b,q in probs.items():out[a+b]+=p*q
        dist=out
    return dist
def measure(where,key,close):
    pools=defaultdict(list)
    for r in words:
        w=r['w']
        if not r['use'] or len(r['k'])!=len(B) or not where(w,r):continue
        if close and (not strong(w)):continue
        pools[key(w,r)].append(w)
    xs=[w for vs in pools.values() for w in vs]
    patterns=[w for w in xs if one(index[w]['k'],B)<=1]
    near=[w for w in patterns if w in neighbors]
    dist=distribution(pools.values())
    assert sum(dist.values())==1
    return [len(xs),len(patterns),sum(w in neighbors for w in xs),len(near),round(float(sum(j*v for j,v in dist.items())),4),round(float(sum(p for j,p in dist.items() if j>=len(near))),6)]
def analyze():
    rows=[]
    for area,where in [('rings',lambda w,r:w in inband),('rings excluding Aries',lambda w,r:w in inband and r['n'] not in (128,129)),('outside sky and zodiac',lambda w,r:r['sec'] not in ['sky','zodiac']),('sky',lambda w,r:r['sec']=='sky'),('outer bands',lambda w,r:w in inband and inband[w][1]=='band1')]:
        for pool,key in [('same panel',lambda w,r:r['p']),('same band or panel',lambda w,r:inband.get(w,r['p'])),('same band or panel and initial',lambda w,r:(inband.get(w,r['p']),r['k'][0]))]:
            for close in (0,1):
                vals=measure(where,key,close)
                rows.append(dict(area=area,pool=pool,firm_second=close,five_sign=vals[0],like_second=vals[1],next_to_first=vals[2],both=vals[3],mean=vals[4],share_at_least_observed=vals[5]))
                if not close:print(area,pool,vals)
    save('return/adjacency.tsv',rows)
if __name__=='__main__':analyze()

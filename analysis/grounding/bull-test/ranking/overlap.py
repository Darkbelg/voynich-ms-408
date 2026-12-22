"""Exploratory controls prompted by the 15 plant panels containing both groups."""
from positions import index,occ,save,Counter,defaultdict,A,B,known,allrows,here,rows
from math import comb
from random import Random
from itertools import product
from statistics import mean

def overlap_test(cells):
    dist={0:1}
    for values in cells.values():
        n=len(values);a=sum(x for x,y in values);b=sum(y for x,y in values)
        if not b:continue
        ways={i:comb(a,i)*comb(n-a,b-i) for i in range(max(0,b+a-n),min(a,b)+1)}
        dp=Counter()
        for u,v in ways.items():
            for j,w in dist.items():dp[j+u]+=v*w
        dist=dp
    joint=sum(x and y for c in cells.values() for x,y in c)
    total=sum(dist.values())
    return dict(observed=joint,expected=round(sum(i*v for i,v in dist.items())/total,4),
                upper=round(sum(v for i,v in dist.items() if i>=joint)/total,6))

panels=defaultdict(list)
for r in known:
    if r['section']=='plant':panels[r['panel']].append(r)
parts=defaultdict(set)
meta={}
for p,g in panels.items():
    for r in g:parts[r['signs']].add(p)
    count=sum(r['signs'].startswith('▲■') and r['signs'] not in (A,B) for r in g)
    meta[p]=(int(g[0]['scan'])//20,(len(g)-1)//50,count//4)
def make_cells(a,b,mode):
    d=defaultdict(list)
    for p,(area,size,opening) in meta.items():
        bucket={'region+length':(area,size),'opening':(opening,), 'region+opening':(area,opening),'length+opening':(size,opening),'full':(area,size,opening),'any':()}[mode]
        d[bucket].append((p in a,p in b))
    return d
summ=[]
for name,which in [
 ('all',lambda r:True),('firm',lambda r:r['firm']=='1'),('clear',lambda r:r['before']==r['after']=='clear'),
 ('not initial',lambda r:r['before']!='start'),('firm non-initial',lambda r:r['firm']=='1' and r['before']!='start')]:
    a,b=({p for p,g in panels.items() if any(which(r) and occ(s,r) for r in g)} for s in (A,B))
    for mode in ('any','region+length','opening','region+opening','length+opening','full'):
        summ.append(dict(sample=name,matching=mode,panelsA=len(a),panelsB=len(b),**overlap_test(make_cells(a,b,mode))))
save('overlap.tsv',summ)
print('overlap',summ[:6],summ[7])
controls=[]
for a,b in product([k for k in parts if 40<=len(parts[k])<=60],[k for k in parts if 18<=len(parts[k])<=28]):
    controls.append(dict(first=a,second=b,first_panels=len(parts[a]),second_panels=len(parts[b]),both_open=int(a.startswith('▲■') and b.startswith('▲■')),**overlap_test(make_cells(parts[a],parts[b],'region+length'))))
save('other-plant-pairs.tsv',sorted(controls,key=lambda r:r['upper']))
for scope in (0,1):
    rr=[r for r in controls if r['both_open']>=scope]
    print('matched controls',scope,sum(r['upper']<=summ[1]['upper'] for r in rr),len(rr))
# Conditional on the exact number of A and B per panel, assign them to distinct
# eligible locations. No crossing a line interruption or a panel edge.
rng=Random(408)
both=parts[A]&parts[B]
draws=20000
stats=Counter()
checks=[]
for p,g in panels.items():
    if p not in both:continue
    targets=[[r for r in g if occ(key,r)] for key in (A,B)]
    na,nb=map(len,targets)
    checks.append(dict(panel=p,eligible=len(g),A=' '.join(t['run'] for t in targets[0]),B=' '.join(t['run'] for t in targets[1]),shared_segment=int(bool(set(t['segment'] for t in targets[0])&set(t['segment'] for t in targets[1])))))
    loc={r['run']:i for i,r in enumerate(g)}
    adj=set()
    for line in index.values():
        if line[0]['panel']!=p:continue
        for r,t in zip(line,line[1:]):
            if r['run'] in loc and t['run'] in loc:adj.add((loc[r['run']],loc[t['run']]))
    for i in range(draws):
        v=rng.sample(range(len(g)),na+nb)
        for j,k in product(v[:na],v[na:]):
            if g[j]['segment']==g[k]['segment']:stats[i,'segment']+=1
            if (j,k) in adj:stats[i,'adjacent']+=1
save('plant-pairs.tsv',checks)
out=[]
for k in ('segment','adjacent'):
    vals=[stats[i,k] for i in range(draws)]
    out.append(dict(rule=k,draws=draws,mean=mean(vals),zeros=vals.count(0),observed=sum(r['shared_segment'] for r in checks)))
assert sum(r['shared_segment'] for r in checks)==0
save('within-panel.tsv',out)
print('placement',out)

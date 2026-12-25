"""Exploratory comparison chosen after seeing the f106v ↔ f115v match."""
from find import *
from random import Random
rng=Random(5659)
prefix=('G1','G87','G3')
curl=('G75',)
selected=[]
table=[]
dist=Counter()
pool=defaultdict(list)
for x in triples():
    l,m,r=key(x)
    if m[:3]!=prefix:continue
    tail=m[3:]
    dist[tail]+=1
    s=x[0][0].scan
    pool[s].append(len(table))
    table.append(tail)
    selected.append(x)
groups=defaultdict(list)
for i,x in enumerate(selected):
    l,m,r=key(x)
    groups[l,r].append(i)
pairs=[]
for members in groups.values():
    for i,j in combinations(members,2):
        if block[selected[i][0][0].scan]!=block[selected[j][0][0].scan]:
            pairs.append((i,j))
def count(z):
    matches=defaultdict(set)
    for i,j in pairs:
        if z[j]==curl:i,j=j,i
        if z[i]==curl:
            l,_,r=key(selected[i])
            matches[z[j]].add((l,r))
    return Counter({k:len(v) for k,v in matches.items()})
actual=count(table)
rivals=[k for k in dist if len(k)==2 and k[-1]!='G75']
samples=[]
for _ in range(999):
    shuffled=table.copy()
    for ids in pool.values():
        idx=ids.copy()
        rng.shuffle(idx)
        for i,j in zip(ids,idx):
            shuffled[i]=table[j]
    samples.append(count(shuffled))
summary=[]
for k in dist:
    if dist[k]<20 and not actual[k]:continue
    values=sorted(s[k] for s in samples)
    summary.append(dict(ending=rep(k),occurrences=dist[k],contexts=actual[k],median=values[499],q95=values[949],
        ge=sum(n>=actual[k] for n in values),any_two_ge=sum(max(s[v] for v in rivals)>=actual[k] for s in samples)))
c.save(here/'endings.tsv',summary)
keep=[i for i in range(len(selected)) if any(i in p for p in pairs)]
c.save(here/'competing.tsv',(site(selected[i]) for i in keep))
print(len(table),len(pairs),len(keep),len(rivals))

"""Exploratory null for allowing one known sign to change in an anchor."""
from test import *
rows=load(True)
S,W=lines(rows,'strict')
reserve=[s for s in S if eligible(s[0],False)]
fit=frames([s for s in S if eligible(s[0],True)],W)
allowed=set(i for r,block,_ in reserve for line,ix in block for i in line if i)
def masked(token):
    for i in range(len(token)):
        yield i,token[:i],token[i+1:]
lookup=defaultdict(set)
for x in allowed:
    for m in masked(W[x]):lookup[m].add(x)
altered=defaultdict(set)
for key in fit:
    for j,x in enumerate(key):
        if any(z not in allowed for z in key[:j]+key[j+1:]): continue
        for m in masked(W[x]):
            for y in lookup[m]-{x}:
                k=key[:j]+(y,)+key[j+1:]
                if len(set(k))>=3:altered[k[:2]].add(k[2:])
hits=score(reserve,altered)
rng=random.Random(419)
controls=[len(score(reserve,altered,rng)) for _ in range(499)]
print('one changed sign, distinct reserve frames',len(hits),'null',sorted(Counter(controls).items()),'mean',sum(controls)/499,'p',(1+sum(x>=len(hits) for x in controls))/500)

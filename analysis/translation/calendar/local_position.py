"""Exploratory test of a competing explanation suggested by the comparison pictures."""
from calendar_sets import *
a=('G63','G57','G63')
b=('G57','G8','G8','G9')
counts=Counter()
for r in load(True):
    if r.k!='line' or r.d=='zodiac':continue
    for i,j in windows(r,[7]):
        if not ok(r,i,j): continue
        t=r.strict[i:j]
        domain=r.d
        for scope in (domain,'total'):
            for pos in ('all','start' if i==0 else 'inside'):
                counts[scope,pos,'positions']+=1
                counts[scope,pos,'first']+=int(t[:3]==a)
                counts[scope,pos,'last']+=int(t[3:]==b)
                counts[scope,pos,'both']+=int(t==a+b)
table(HERE/'local-position.tsv', (dict(scope=s,position=p,**{k:counts[s,p,k] for k in ('positions','first','last','both')})
                                  for s in sorted({s for s,p,k in counts}) for p in ('all','start','inside')))

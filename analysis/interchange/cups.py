"""Does the one-cup versus two-cup distinction predict a different neighbour?"""
import follow
from test import pairs,show,save
from collections import Counter
X,Z='◇▲■●●★✚','◇▲■●★✚'
scores=[];rows=[]
for mode in ('book','strict','clear','join'):
    data=list(pairs(mode))
    for side in ('before','after'):
        s=follow.separate(mode,data,side,T=(X,Z))
        scores.append({key.replace('_Y','_Z'):val for key,val in s.items()})
        for shape in (X,Z):
            neighbours=Counter()
            for f,n,i,end,x,y,a,d in data:
                l,r=show(x),show(y)
                if side=='before':l,r=r,l
                if l==shape:neighbours[r]+=1
            rows.append(dict(mode=mode,side=side,shape=shape,n=neighbours.total(),unique=len(neighbours),head=sum(t for r,t in neighbours.items() if r.startswith('◇')),
                             top=' '.join(k+'×'+str(v) for k,v in neighbours.most_common(10))))
save('cups.tsv',rows)
save('cup-test.tsv',scores)

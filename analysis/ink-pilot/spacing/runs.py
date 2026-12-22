"""Descriptive check for clustering of locally wide gaps. No implied reading order."""
from score import *
from math import comb
a=measure(list(csv.DictReader(open('map.csv'))))
rows=[['id','track','eligible','large','successive_large','random_expectation','one_other_between','random_expectation_one','density_matched_pairs','wins','ties','losses']]
for (d,i),g in groupby(a,lambda r:(r['id'],r['track'])):
 q=list(g)
 if q[0]['type']!='p' or len(q)<10:continue
 n=len(q)
 big=[r['rank']>=.8 for r in q]
 k=sum(big)
 # All positions exchangeable given n and k. Compare neighboring pairs and two apart.
 prob=k*(k-1)/(n*(n-1))
 def adjacent(j):return sum(u and v for u,v in zip(big,big[j:]))
 pairs=[r for r in q if 'control' in r and abs(r['density']-r['control']['density'])<=1]
 rows.append([d,i,n,k,adjacent(1),prob*(n-1),adjacent(2),prob*(n-2),len(pairs),
              sum(delta(r)>0 for r in pairs),sum(delta(r)==0 for r in pairs),sum(delta(r)<0 for r in pairs)])
emit('runs',rows)
def totals(v):return [round(sum(w[i] for w in v),2) for i in range(2,len(rows[0]))]
print(totals(rows[1:]))
for d,g in groupby(rows[1:],lambda r:r[0]):print(d,totals(list(g)))

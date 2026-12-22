"""Exploratory paired comparison with the first continuation of another entry."""
from openings import *
data=[]
for s in range(183,206):
 if s in (184,185):continue
 rr=[r for (q,r),v in sorted(stars.items()) if q==s and v]
 for r,t in zip(rr[::2],rr[1::2]):
  if stars.get((s,r+1))!=0 or stars.get((s,t+1))!=0 or not all((s,i) in stars for i in range(r,t)):continue
  a,b=rows[s,r+1],rows[s,t+1]
  ab=[(i,u,v) for i in range(min(len(a),len(b))-4) if (u:=match(a,i,5,'variant')) and (v:=match(b,i,5,'variant'))]
  if not ab:continue
  for start,other,swap in [(r,t,False),(t,r,True)]:
   for j in (0,1,'any'):
    w=samples(rows[s,start],'variant',j,5)
    if not w:continue
    hits=[[f'{w[k]}:{i}' for i,*uv in ab if (k:=uv[which]) in w] for which in (int(swap),1-int(swap))]
    data.append([s,start,other,j,len(ab),*[' '.join(h) for h in hits]])
table('continuations.tsv','scan start control skip offsets own other',data)
for j in (0,1,'any'):
 d=[x for x in data if x[3]==j]
 print(j,len(d),Counter((bool(x[5]),bool(x[6])) for x in d))

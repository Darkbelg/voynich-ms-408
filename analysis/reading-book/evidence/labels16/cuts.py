"""Look up the two parts of each challenged run in other paragraphs."""
from .test import *
def main():
 ps=edition()
 rr=rows(ps)
 spans=[(204042011,204042021,204042016),(60010003,60010008,60010006),(61015008,61015015,61015011),(137021034,137021039,137021036),(204003041,204003046,204003043)]
 d=defaultdict(list)
 requested=[]
 for a,b,selected in spans:
  for row in rr[a//1000000]:
   if a not in {t.ink for t in row.sites}:continue
   u=[t for t in row.sites if a<=t.ink<=b]
   assert u[0].ink==a and u[-1].ink==b
   for i in [*range(2,len(u)-1),0]:
    for role,part in ([('L',u[:i]),('R',u[i:])] if i else [('all',u)]):
     d[tags(part)].append((a,b,u[i-1].ink,role,selected))
     requested.append((tags(part),a,b,u[i-1].ink,role,selected))
 lengths=sorted(set(map(len,d)))
 witnesses=defaultdict(list)
 for s,r,x in lines(rr):
  if r.n in ps[s-1].get('detachedRows',[]):continue
  t=tags(x)
  for i in range(1,len(x)-2):
   for j in lengths:
    if i+j>=len(x):break
    z=t[i:i+j]
    if z not in d or not (t[i-1] and t[i+j]):continue
    intervals=[v.box[0]-u.box[2] for u,v in zip(x[i-1:i+j],x[i:i+j+1])]
    if max(intervals)>150:continue
    a,b=intervals[0],intervals[-1]
    inner=max(intervals[1:-1])
    witnesses[z].append(dict(scan=s,row=r.n,first=x[i].ink,last=x[i+j-1].ink,left=a,right=b,inside=inner,
      enclosed=int(min(a,b)>max(inner,0)),fixed=int(min(a,b)>=15>inner),box=box(x[i:i+j]),book=url(s,x[i]),
      photo=str(ROOT/ps[s-1]['source']),original=ps[s-1]['yale']))
 result=[]; examples=[]
 for z,a,b,c,role,selected in requested:
  g=[r for r in witnesses[z] if r['scan']!=a//1000000]
  meta=dict(target=a,end=b,cut=c,side=role,length=len(z),chosen=int(c==selected))
  result.append(dict(**meta,count=len(g),enclosed=sum(t['enclosed'] for t in g),fixed=sum(t['fixed'] for t in g),scans=len(set(t['scan'] for t in g if t['fixed']))))
  if c==selected:
   ex=sorted((t for t in g if t['fixed']),key=lambda t:(-min(t['left'],t['right'])+t['inside'],t['first']))
   examples.extend(dict(**meta,**t) for t in ex[:6])
 write(OUT/'cuts.tsv',result)
 write(OUT/'examples.tsv',examples)
if __name__=='__main__':main()

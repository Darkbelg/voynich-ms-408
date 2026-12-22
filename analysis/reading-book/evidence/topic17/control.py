"""Follow-up to 30 vs 12 apparent recurrences. Count once, then condition on the same entry start."""
from test import *
def main():
 d=defaultdict(list)
 ps=edition()
 rr=rows(ps)
 dm={}
 for k in ('book',15,20):
  for spec,s,ts,items in collect(ps,rr,k):
   if spec[1:]!=('0',2):continue
   for i,z in enumerate(items):
    if i+1<len(ts) and ts[i] and ts[i+1]:
     for a,q in z:
      b=ts[i+1]
      dm[k,a.a,b.a,q.a]=(a.x,b.x,q.x)
    if i==0 or not ts[i] or not ts[i-1]:continue
    a=ts[i]
    if len(a.x)<4:continue
    def tests(ww):return Counter(q.n for h,q in ww if q.x==a.x[1:])
    prev,post=items[i-1],items[i]
    for label,maxdist in [('any',10000),('one',1),('two',2),('balanced',min(a.n-ts[i-1].n-1,(ts[i+1].n-a.n-1 if i+1<len(ts) and ts[i+1] else 0)))]:
     if maxdist<1:continue
     l=[(h,q) for h,q in prev if a.n-q.n<=maxdist]
     r=[(h,q) for h,q in post if q.n-a.n<=maxdist]
     if not l or not r:continue
     d[str(k),label].append(dict(scan=s,position=a.a,opening=' '.join(a.x),prior=len(l),next=len(r),before=tests(l).total(),after=tests(r).total()))
 out=[]
 for (k,l),z in d.items():
  out.extend(dict(mode=k,test=l,**q) for q in z)
  print(k,l,len(z),sum(t['before'] for t in z),sum(t['after'] for t in z),sum(bool(t['before']) for t in z),sum(bool(t['after']) for t in z),sum(t['prior'] for t in z),sum(t['next'] for t in z))
 write(OUT/'controls.tsv',out)
 for modes in [('book',),('book',15),('book',15,20)]:
  z=[(i,x) for (k,*i),x in dm.items() if k=='book' and all(dm.get((h,*i))==x for h in modes)]
  for f in (0,1):
   zz=[(i,x) for i,x in z if x[f][1:]==x[-1]]
   print(modes,f,len(z),len(zz),len(set(i[f] for i,x in zz)),Counter(x[f][0] for i,x in zz))
if __name__=='__main__':main()

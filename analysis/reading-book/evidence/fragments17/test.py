"""Edition 16. Test possible words across a layout interruption."""
from ..model import book, rows, write, table, HERE, RESERVE, PARTS
from ..switch14.predict import leaf
from ..distances.find import full, gap, ROOT
from ..hidden.predict import box
from itertools import groupby, pairwise
from collections import defaultdict, Counter
from hashlib import sha256
from statistics import mean
OUT=HERE/'fragments17'
SHA='939103ddce9c26e8d4ac1c01b12daf379e07982964edc9e6bc63dc3271a236e2'
def edition():
 if sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()==SHA:return book()
 from ..carry.previous import pages
 return pages('edition16')
def segments(ps):
 for s,rr in rows(ps).items():
  if s in PARTS|{129,130}:continue
  p=ps[s-1]
  for r in rr:
   if r.kind!='line' or r.bad or r.unsure or r.n in p.get('detachedRows',[]):continue
   yield r,p,[list(seg) for _,seg in groupby(r.sites,key=lambda a:a.seg)]
def items(r,u):
 return tuple(full(a) if a.codes else None for a in u),[999]+[gap(a,b) for a,b in pairwise(u)]
def build(data,k):
 one=defaultdict(list)
 two=defaultdict(list)
 pairs=defaultdict(list)
 segments=[]
 targets=[]
 for r,p,segs in data:
  for u in segs:
   w,d=items(r,u)
   cuts=[i for i in range(1,len(u)) if d[i]>=k]
   segments.append((r,u,w,d,cuts))
   for i in range(1,len(u)):
    if -25<=d[i]<=150 and all(w[i-1:i+1]):pairs[w[i-1:i+1]].append((r.s,d[i]))
   for a,b in pairwise(cuts):
    if all(w[a-1:b+1]) and all(-25<=v<=150 for v in d[a:b+1]):
     one[w[a:b]].append((r,u,d,a,b))
     if len(w[a:b])>=4:
      for i in range(a+2,b-1):
       targets.append((r,u,d,a,i,b))
   for a,i,b in zip(cuts,cuts[1:],cuts[2:]):
    if i-a>=2 and b-i>=2 and all(w[a-1:b+1]) and all(-25<=v<=150 for v in d[a:b+1]):
     targets.append((r,u,d,a,i,b))
    if all(w[a-1:b+1]) and all(-25<=v<=150 for v in d[a:b+1]):
     two[w[a:b]].append((r,u,d,a,b,i-a))
 return one,two,pairs,segments,targets
def windows(data,k):
 records=[]
 for r,p,segs in data:
  for L,R in pairwise(segs):
   u=L+R
   w,d=items(r,u)
   m=len(L)
   a=next((i for i in reversed(range(1,m)) if d[i]>=k),None)
   b=next((i for i in range(m+1,len(u)) if d[i]>=k),None)
   if a is None or b is None:continue
   if not all(w[a-1:b+1]) or not all(-25<=v<=150 for v in d[a:m]+d[m+1:b+1]):continue
   t=dict(cut=k,scan=r.s,folio=p['label'],row=r.n,left=L[-1].ink,right=R[0].ink,first=u[a].ink,last=u[b-1].ink,L=m-a,R=b-m,
     trial=p['evidence'][L[-1].idx][0],grade=p['evidence'][L[-1].idx][1],gap=d[m],gaps=' '.join(map(str,d[a:b+1])),
     prior=w[a-1],after=w[b],left_box=box(u[a:m]),right_box=box(u[m:b]),local=str(ROOT/p['source']),yale=p['yale'])
   records.append((t,w[a:m],w[m:b]))
 return records
def parts(w,n,s,one,two,pairs,k):
 ls=leaf(s)
 c=[v for v in one.get(w,[]) if leaf(v[0].s)!=ls]
 j=[v for v in two.get(w,[]) if leaf(v[0].s)!=ls]
 z=Counter(v[-1]-n for v in j)
 p=[d for sc,d in pairs.get(w[n-1:n+1],[]) if leaf(sc)!=ls]
 return dict(form=' '.join(w),whole=len(c),leaves=len({leaf(v[0].s) for v in c}),split=z[0],minus=z[-1],plus=z[1],other=sum(v for h,v in z.items() if abs(h)>1),pair_close=sum(v<k for v in p),pair_wide=sum(v>=k for v in p),
  halfL=sum(leaf(v[0].s)!=ls for v in one.get(w[:n],[])),halfR=sum(leaf(v[0].s)!=ls for v in one.get(w[n:],[])))
def compute(data,k):
 one,two,pairs,segs,targets=build(data,k)
 win=windows(data,k)
 result=[]
 match=[]
 need=defaultdict(list)
 for t,L,R in win:
  a=dict(t,**parts(L+R,len(L),t['scan'],one,two,pairs,k),complex=0)
  result.append(a)
  need[L+R].append(a)
 lengths={len(w) for w in need}
 for r,u,w,d,cuts in segs:
  for i in cuts:
   for b in cuts:
    if b-i not in lengths or w[i:b] not in need:continue
    if not all(w[i-1:b+1]) or not all(-25<=v<=150 for v in d[i:b+1]):continue
    for t in need[w[i:b]]:
     if leaf(t['scan'])==leaf(r.s):continue
     edge=i+t['L']
     interior=[j-edge for j in cuts if i<j<b]
     cl='complex' if len(interior)>1 else 'whole' if not interior else 'split' if interior==[0] else 'shift'
     t['complex']+=int(cl=='complex')
     match.append(dict(cut=k,target=t['left'],target_right=t['right'],scan=r.s,row=r.n,kind=cl,first=u[i].ink,last=u[b-1].ink,left=u[edge-1].ink,right=u[edge].ink,center=d[edge],gaps=' '.join(map(str,d[i:b+1])),shifts=' '.join(map(str,interior)),box=box(u[i:b]),previous=w[i-1],after=w[b]))
 return result,match
def main():
 data=list(segments(edition()))
 out=[];matches=[]
 for k in (15,10,20):
  z,m=compute(data,k)
  out+=z
  matches+=m
  print(k,len(z),len(m),flush=True)
 write(OUT/'targets.tsv',out)
 write(OUT/'copies.tsv',matches)
if __name__=='__main__':main()

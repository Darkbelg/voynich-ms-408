"""Recount boundaries site by site from edition 17 independently of pair extraction."""
from .test import edition,O,table,Counter,defaultdict,groupby,band,PARTS,write
from collections import namedtuple
from itertools import combinations
from hashlib import file_digest
Pt=namedtuple('Pt','id start end word cut')

def rawpages():
 for p in edition():
  s=p['scan']
  if s in PARTS|{129,130} or not 3<=s<=206:continue
  j=0
  reason=iter(p['divisions'])
  for n,k,units in p['lines']:
   bad=False;seq=[]
   for _,seg,_,_,_,marks in units:
    bad|=next(reason)=='inside'
    for id,part in groupby(marks,key=lambda x:x[0]):
     u=list(part);j+=len(u)
     word='+'.join(m[2] or m[1] for m in u) if all(m[1]!='?' and not m[4] for m in u) else ''
     seq.append((seg,Pt(id,min(m[5][0] for m in u),max(m[5][2] for m in u),word,p['evidence'][j-1][0]=='space')))
   if bad or k!='line' or n in p.get('detachedRows',[]) or n in p.get('layout',{}).get('open',[]):continue
   yield s,n,[[u[1] for u in g] for _,g in groupby(seq,key=lambda x:x[0])]
  assert next(reason,None) is None

def tally(data,k):
 actual={};pats=defaultdict(Counter);words=defaultdict(Counter)
 for s,n,line in data:
  b=band(s)
  def widths(pts):
   return [0]+[v.start-u.end for u,v in zip(pts,pts[1:])]
  def cuts(u,d):
   return [False]+[u[i-1].cut if k=='book' else d[i]>=k for i in range(1,len(u))]
  def add(u,d,sp,i,join=False):
   l=i-1
   while l>0 and not sp[l]:l-=1
   e=i+1
   while e<len(u) and not sp[e]:e+=1
   if l==0 or e==len(u) or e-l>12 or min(i-l,e-i)<2:return
   if not all(t.word for t in u[l-1:e+1]):return
   if not all(-25<=d[h]<=150 for h in range(l,e+1) if h!=i or not join):return
   seq=tuple(v.word for v in u[l:e])
   actual[str(u[i-1].id)]=(s,n,i-l,seq,-1 if join else int(sp[i]),d[i])
  for u in line:
   d=widths(u);sp=cuts(u,d)
   for i in range(1,len(u)):
    add(u,d,sp,i)
    if -25<=d[i]<=150:
     for m in (1,2):
      if i>=m and i+m<=len(u):
       w=tuple(v.word for v in u[i-m:i+m])
       if all(w):pats[w][b,int(sp[i])]+=1
    if not sp[i] or not u[i-1].word:continue
    where=0
    for j in range(i+1,min(i+13,len(u))):
     if not all(-25<=f<=150 for f in d[i:j+1]) or not u[j-1].word:break
     if sp[j]:
      if u[j].word:words[tuple(t.word for t in u[i:j])][b,where]+=1
      if where:break
      where=j-i
  for x,y in zip(line,line[1:]):
   u=x+y;d=widths(u);sp=cuts(u,d)
   add(u,d,sp,len(x),True)
 totals=Counter()
 for t in table(O/f'{k}-sites.tsv'):
  s,n,l,w,h,d=actual.pop(t['left'])
  assert [str(i) for i in [s,n,l,' '.join(w),h,d]]==[t[q] for q in ['scan','row','L','sequence','actual','gap']]
  def cnt(a,i):
   return sum(a[j,i] for j in range(1,7) if j!=band(s))
  for key,text,c in [('whole',w,0),('pair',w,l),('Lcopies',w[:l],0),('Rcopies',w[l:],0)]:
   assert cnt(words[text],c)==int(t[key])
  for key,i in [('two',1),('four',2)]:
   a=pats[w[l-i:l+i]]
   score=cnt(a,1)-cnt(a,0)
   assert float(t[key])==(1 if score>0 else 0 if score<0 else .5)
  totals[h]+=1
 assert not actual
 print(k,totals,flush=True)
 return dict(cut=k,split=totals[1],whole=totals[0],change=totals[-1])
if __name__=='__main__':
 data=list(rawpages())
 write(O/'verified.tsv',[tally(data,k) for k in (15,'book',10,20)])
 for t in table(O/'sources.tsv'):
  with open(t['local'],'rb') as f:assert file_digest(f,'sha256').hexdigest()==t['sha256']

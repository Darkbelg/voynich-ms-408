"""Edition 16. Test openings and two otherwise exchangeable internal locations."""
from pathlib import Path
from collections import Counter, defaultdict
from itertools import groupby,product,pairwise
from hashlib import sha256
from statistics import mean
import sys,math
OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(OUT.parents[1]))
from evidence.model import HERE,book,rows,table,write,RESERVE,PARTS
from evidence.distances.find import full,gap,ROOT
from evidence.hier15.search import related
from evidence.switch14.predict import leaf
SHA='939103ddce9c26e8d4ac1c01b12daf379e07982964edc9e6bc63dc3271a236e2'
def edition():
 if sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()==SHA:return book()
 from evidence.carry.previous import pages
 return pages('edition16')
class G:
 def __init__(self,r,p,i,j):
  u=r.sites
  self.n=r.n
  self.s=r.s
  v=u[i:j]
  self.a=v[0].ink
  self.b=v[-1].ink
  self.valid=bool(all(a.codes for a in v) and len({a.seg for a in v})==1)
  self.x=tuple(map(full,v))
  self.open=any(p['evidence'][a.idx][1]=='open' for a in v[:-1])
  self.box=tuple(f(t.box[h] for t in v) for h,f in enumerate((min,min,max,max)))
  self.width=self.box[2]-self.box[0]
  self.dl=gap(u[i-1],v[0]) if i and u[i-1].seg==u[i].seg else None
  self.dr=gap(v[-1],u[j]) if j<len(u) and u[j].seg==v[-1].seg else None
  self.left=full(u[i-1]) if self.dl!=None and u[i-1].codes else ''
  self.right=full(u[j]) if self.dr!=None and u[j].codes else ''
  self.inner=[gap(a,b) for a,b in pairwise(v)]
  self.eligible=bool(self.valid and len(v)>=3 and self.left and self.right)
 def desc(self,name):
  return {name+'_'+k:v for k,v in dict(row=self.n,first=self.a,last=self.b,form=' '.join(self.x),box=' '.join(map(str,self.box)),open=int(self.open),left=self.dl,right=self.dr,gaps=' '.join(map(str,self.inner))).items()}
def groups(r,p,k):
 u=r.sites
 edges=[0]+[i for i in range(1,len(u)) if (p['evidence'][u[i-1].idx][0]=='space' if k=='book' else gap(u[i-1],u[i])>=k)]+[len(u)]
 return [G(r,p,i,j) for i,j in pairwise(edges)]
def sample(s):
 return 'reserve' if leaf(s) in {leaf(i) for i in RESERVE} else 'dev'
def collect(ps,rr,k):
 stars={(int(t['scan']),int(t['row'])) for t in table(HERE/'direct15/turns.tsv') if t['star']=='1'}
 for s,rs in rr.items():
  if s in PARTS|{129,130} or not 3<=s<=206:continue
  p=ps[s-1]
  good={r.n:groups(r,p,k) for r in rs if r.kind=='line' and not r.bad and not r.unsure and r.n not in p.get('detachedRows',[])}
  for step in (0,-1,1,'star','layout'):
   if step=='star' and not 183<=s<=206:continue
   def starts(r):
    if step=='star':return (s,r.n+1) in stars
    if step=='layout':return r.end
    return p['evidence'][r.sites[-1].idx][0]=='stop'
   for _,rows0 in groupby(enumerate(sorted(good)),lambda t:t[1]-t[0]):
    ids=[n for _,n in rows0]
    a,b=min(ids),max(ids)+1
    cuts=[r.n+1+(step if type(step)==int else 0) for r in rs if a<=r.n<b-1 and starts(r)]
    cuts=[a]+[n for n in cuts if a<n<b]+[b]
    if len(cuts)<3:continue
    for m in (0,1):
     titles=[good[i][m] if len(good[i])>=m+2 else None for i in cuts[:-1]]
     titles=[t if t and t.valid and t.dr!=None and (not m or t.dl!=None) else None for t in titles]
     entries=[[(t,q) for n in range(i+1,j) for q in good[n] if q.eligible] if t else [] for t,(i,j) in zip(titles,pairwise(cuts))]
     yield (str(k),str(step),m+1),s,titles,entries

def echoes(ps,d):
 hits=[]; agg=[]
 for spec,records in d.items():
  k,step,m=spec
  tests=defaultdict(Counter)
  for s,titles,entries in records:
   p=ps[s-1]
   for i,z in enumerate(entries):
    for a,q in z:
     for nxt in (i+1,i-1):
      if not 0<=nxt<len(titles) or not (b:=titles[nxt]):continue
      diff=abs(q.n-b.n)-(q.n-a.n)
      for name,aa,bb in [('full',a.x,b.x),('drop',a.x[1:],b.x[1:])]:
       x=int(q.x==aa);y=int(q.x==bb)
       for label in (['prior'] if nxt<i else ['next']+(['equal'] if not diff else [])+(['similar'] if abs(diff)<=1 else [])):
        for samp in ('all',sample(s)):
         tests[name,label,samp][x,y]+=1
       if x or y:hits.append(dict(mode=k,step=step,position=m,test=name,sample=sample(s),scan=s,folio=p['label'],rival='next' if nxt>i else 'prior',delta=diff,own=x,other=y,**a.desc('start'),**q.desc('target'),**b.desc('foil'),local=str(ROOT/p['source']),yale=p['yale']))
  for (name,label,samp),c in tests.items():
   agg.append(dict(mode=k,step=step,position=m,test=name,rival=label,sample=samp,N=c.total(),own=c[1,0],other=c[0,1],both=c[1,1]))
 write(OUT/'matches.tsv',hits)
 write(OUT/'echo.tsv',agg)
def main():
 ps=edition();rr=rows(ps)
 d=defaultdict(list)
 for k in ('book',15,20):
  for spec,s,ts,items in collect(ps,rr,k):
   d[spec].append((s,ts,items))
 echoes(ps,d)
 if 'swaps' in globals():swaps(ps,d)
def swaps(ps,d):
 cases=[];agg=[];compact=[]
 for (k,step,m),records in d.items():
  train=Counter(); specific=defaultdict(Counter)
  for s,ts,items in records:
   if sample(s)!='dev':continue
   for a,q in (t for z in items for t in z):
    train[a.x[-2:],q.x]+=1
    specific[leaf(s)][a.x[-2:],q.x]+=1
  data=[]
  for s,ts,items in records:
   def hits(a,x):
    tag=a.x[-2:],x.x
    return train[tag]-specific[leaf(s)][tag]
   def overlap(a,x):
    return 2*(Counter(a.x)&Counter(x.x)).total()/(len(a.x)+len(x.x))
   def sign(n):return int(n>1e-8)-int(n< -1e-8)
   for i,(l,r) in enumerate(pairwise(items)):
    for (a,x),(b,y) in product(l,r):
     if x.n-a.n!=y.n-b.n or x.x==y.x or len(x.x)!=len(y.x) or abs(x.width-y.width)>15:continue
     combo=list(product((a,b),(x,y)))
     sim=[overlap(f,g) for f,g in combo]
     h=[hits(f,g)+.5 for f,g in combo]
     rec=dict(mode=k,step=step,position=m,sample=sample(s),scan=s,lag=x.n-a.n,near=int(any(related(f.x,g.x) for f,g in combo)),left=int(x.left==y.left),right=int(x.right==y.right),unresolved=int(any(g.open for g in (a,b,x,y))),diff=abs(x.width-y.width),overlap=sign(sim[0]+sim[3]-sim[1]-sim[2]),association=sign(h[0]*h[3]-h[1]*h[2]),ax=a.a,bx=b.a,x=x.a,y=y.a,counts=' '.join(str(int(v-.5)) for v in h))
     data.append(rec)
     if k=='book' and step=='0':
      compact.append(dict(**rec,**a.desc('first'),**b.desc('second'),**x.desc('initial'),**y.desc('later')))
  cases.extend(data)
  for sample0 in ('all','reserve','dev'):
   z=[t for t in data if sample0 in ('all',t['sample'])]
   clean=[t for t in z if not t['near']]
   for subset,group in [('all',z),('far',clean),('both',[t for t in clean if t['left'] and t['right']]),('either',[t for t in clean if t['left'] or t['right']]),('strict',[t for t in clean if not t['unresolved']]),('first',[next(g) for _,g in groupby(clean,key=lambda r:r['scan'])])]:
    if not group:continue
    for f in ('overlap','association'):
     c=Counter(t[f] for t in group); byscan=[mean(t[f] for t in q) for s,q in groupby(group,key=lambda t:t['scan'])]
     agg.append(dict(mode=k,step=step,position=m,sample=sample0,subset=subset,method=f,n=len(group),wins=c[1],ties=c[0],losses=c[-1],scans=len(byscan),per_scan=round(mean(byscan),5)))
 write(OUT/'cases.tsv',cases);write(OUT/'scores.tsv',agg);write(OUT/'passages.tsv',compact)
if __name__=='__main__':main()

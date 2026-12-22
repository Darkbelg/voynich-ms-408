"""Cross-leaf prediction of isolated writing intervals. No visual identifications."""
from ..model import book, rows, write, table, HERE, RESERVE, PARTS, fold
from ..switch14.predict import leaf
from ..distances.find import full, gap, ROOT
from ..hidden.predict import box
from itertools import groupby, pairwise, combinations
from collections import defaultdict, Counter
from hashlib import sha256
from statistics import mean
import csv, gzip
O=HERE/'join18'
SHA='8bb07cb02765526c675485e4c4d8eca7b6bcf8d829ef6a3c31a29c08e1e7a121'
HELD={leaf(s) for s in RESERVE}
def edition():
 if sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()==SHA:return book()
 from ..carry.previous import pages
 return pages('edition17')
def band(s):return 0 if leaf(s) in HELD else fold(leaf(s))
def exposure():
 seen={(int(t['scan']),int(i)) for t in table(HERE/'unused16/rows.tsv') for i in t['packet_ids'].split()}
 for name in ['slot16','carry17']:
  seen.update((int(t['scan']),int(t['ink'])) for t in table(HERE/name/'observations.tsv'))
 seen.update((int(t['scan']),int(i)) for t in table(HERE/'carry17/tips/observations.tsv') for i in t['inks'].split())
 return seen
def segments(ps):
 for s,rr in rows(ps).items():
  if s in PARTS|{129,130} or not 3<=s<=206:continue
  p=ps[s-1]
  for r in rr:
   if r.kind!='line' or r.bad or r.unsure or r.n in p.get('detachedRows',[]):continue
   yield r,p,[list(seg) for _,seg in groupby(r.sites,key=lambda a:a.seg)]
def items(p,u,k):
 w=tuple(full(a) if a.codes else None for a in u)
 d=[999]+[gap(a,b) for a,b in pairwise(u)]
 cuts=[i for i in range(1,len(u)) if (p['evidence'][u[i-1].idx][0]=='space' if k=='book' else d[i]>=k)]
 return w,d,cuts
def text(x):return ' '.join(map(str,x))
def make(data,k,seen):
 matches=defaultdict(list)
 local=defaultdict(Counter)
 jobs=[]
 for r,p,segs in data:
  s=r.s; f=band(s)
  def add(u,w,d,a,m,b,join):
   if m-a<2 or b-m<2 or b-a>12 or not all(w[a-1:b+1]):return
   if not all(-25<=v<=150 for v in d[a:m]+d[m+1:b+1]):return
   t,g,_=p['evidence'][u[m-1].idx]
   jobs.append((dict(cut=k,scan=s,folio=p['label'],band=f,row=r.n,kind='join' if join else 'line',first=u[a].ink,last=u[b-1].ink,left=u[m-1].ink,right=u[m].ink,
     L=m-a,R=b-m,actual=-1 if join else int(t=='space' if k=='book' else d[m]>=k),gap=d[m],trial=t,grade=g,previous=w[a-1],after=w[b],
     gaps=text(d[a:b+1]),boxL=box(u[a:m]),boxR=box(u[m:b]),inks=text(v.ink for v in u[a:b]),seen=text(v.ink for v in u[a:b] if (s,v.ink) in seen)),w[a:b]))
  for u in segs:
   w,d,c=items(p,u,k)
   for i in range(1,len(u)):
    if -25<=d[i]<=150 and all(w[i-1:i+1]):
     for n in (1,2):
      if i>=n and i+n<=len(u) and all(w[i-n:i+n]):local[w[i-n:i+n]][f,int(i in c)]+=1
   for i,a in enumerate(c):
    for j in range(i+1,len(c)):
     b=c[j]
     if b-a>12:break
     if not all(w[a-1:b+1]) or not all(-25<=v<=150 for v in d[a:b+1]):continue
     nested=tuple(x-a for x in c[i+1:j])
     matches[w[a:b]].append((s,r.n,tuple(u[a:b]),nested,tuple(d[a:b+1]),w[a-1],w[b]))
     if len(nested)==0:
      for m in range(a+2,b-1):add(u,w,d,a,m,b,False)
     elif len(nested)==1:add(u,w,d,a,c[i+1],b,False)
  for l,h in pairwise(segs):
   u=l+h;m=len(l)
   w,d,c=items(p,u,k)
   a=max((i for i in c if i<m),default=None);b=min((i for i in c if i>m),default=None)
   if a and b:add(u,w,d,a,m,b,True)
 return matches,local,jobs
def vote(a,b):return 1 if a>b else 0 if a<b else .5
def classof(c,m):return 'whole' if not c else 'pair' if c==(m,) else 'shift' if len(c)==1 else 'many'
def train(s,f):return band(s) not in (0,f)
def measure(data,k,seen):
 matches,local,jobs=make(data,k,seen)
 out=[];copies=[];fakes=[]
 swaps=defaultdict(list)
 for t,w in jobs:
  m=t['L']; f=t['band'];s=t['scan']
  def cnt(u,split=()):return sum(train(z[0],f) and z[3]==split for z in matches.get(u,()))
  def localvote(n):
   z=local[w[m-n:m+n]]
   return vote(*[sum(z[ff,y] for ff in range(1,7) if ff!=f) for y in (1,0)])
  counts=Counter()
  leaves=defaultdict(set)
  for sc,n,u,c,d,l,r in matches.get(w,()):
   if leaf(sc)==leaf(s):continue
   kind=classof(c,m)
   diff=(l!=t['previous'] and r!=t['after'])
   counts['other_'+kind]+=1
   if train(sc,f):
    counts[kind]+=1
    leaves[kind].add(leaf(sc))
    if diff:counts['diff_'+kind]+=1
   copies.append(dict(cut=k,target=t['left'],target_scan=s,target_first=t['first'],scan=sc,row=n,kind=kind,training=int(train(sc,f)),different=int(diff),first=u[0].ink,last=u[-1].ink,
     left=u[m-1].ink,right=u[m].ink,center=d[m],cuts=text(c),gaps=text(d),box=box(u),previous=l,after=r,seen=text(v.ink for v in u if (sc,v.ink) in seen)))
  ab=w[:m];bc=w[m:]
  out.append(dict(t,sequence=text(w),**{h+v:counts[h+v] for h in ('','diff_','other_') for v in ('pair','whole','shift','many')},pair_leaves=len(leaves['pair']),whole_leaves=len(leaves['whole']),
    Lcopies=cnt(ab),Rcopies=cnt(bc),pair_vote=vote(counts['pair'],counts['whole']),two=localvote(1),four=localvote(2)))
  if t['actual']==1:
   swaps[f,m,len(bc),ab[-1],bc[0]].append((t,ab,bc,counts['pair']))
 for (f,m,_,_,_),U in swaps.items():
  for (x,a,b,h),(y,c,d,i) in combinations(U,2):
   if a==c or b==d or (x['scan']==y['scan'] and set(x['inks'].split()) & set(y['inks'].split())):continue
   j=cnt(a+d,(m,));l=cnt(c+b,(m,))
   fakes.append(dict(cut=k,band=f,scan=x['scan'],scan2=y['scan'],first=x['left'],second=y['left'],ab=h,cd=i,ad=j,cb=l,
     presence=vote((h>0)+(i>0),(j>0)+(l>0)),frequency=vote(h+i,j+l)))
 return out,copies,fakes
def summarize(out):
 z=[]
 for panel in ['reserve','development']:
  u=[t for t in out if (t['band']==0)==(panel=='reserve')]
  print(panel,len(u),Counter(t['actual'] for t in u))
  for label,check in [('all',lambda t:True),('different',lambda t: t['diff_pair']+t['diff_whole']>0),('unseen',lambda t:not t['seen']),('long',lambda t:t['L']+t['R']>=7),('independent',lambda t:t['Lcopies']>0 and t['Rcopies']>0),('strong',lambda t:max(t['pair_leaves'],t['whole_leaves'])>=2),('clear',lambda t:t['gap']<=8 or t['gap']>=22)]:
   for y in [1,0,-1]:
    a=[t for t in u if check(t) and t['actual']==y]
    p='diff_' if label=='different' else ''
    b=[t for t in a if t[p+'pair']+t[p+'whole']>0]
    def score(scores):return sum(1-abs(y-v) for v in scores) if y>=0 else ''
    v=[vote(t[p+'pair'],t[p+'whole']) for t in b]
    q=dict(cut=out[0]['cut'],panel=panel,sample=label,truth=y,questions=len(a),answerable=len(b),distinct=len(set((t['sequence'],t['L']) for t in b)),scans=len(set(t['scan'] for t in b)),
     recombined=sum(t['Lcopies']>0 and t['Rcopies']>0 for t in a),split=sum(i==1 for i in v),close=sum(i==0 for i in v),ties=sum(i==.5 for i in v),pair=score(v),two=score(t['two'] for t in b),four=score(t['four'] for t in b),shift_only=sum(t[p+'shift']>0 and not(t[p+'pair']+t[p+'whole']) for t in a))
    z.append(q)
    if label=='all':print(q)
 return z
def swapscore(fakes):
 out=[]
 for label in ('scan','band'):
  for panel in ('reserve','development'):
   u=[t for t in fakes if (t['scan']==t['scan2'])==(label=='scan') and (t['band']==0)==(panel=='reserve')]
   for key in ('frequency','presence'):
    c=Counter(t[key] for t in u)
    out.append(dict(cut=fakes[0]['cut'],group=label,panel=panel,key=key,questions=len(u),wins=c[1],ties=c[.5],losses=c[0],rows=len(set(x for t in u for x in (t['first'],t['second'])))))
 return out
def sources(used):
 out=[]
 with (ROOT/'analysis/dictionary/10-review/corpus/sources.csv').open() as f:
  for t in csv.DictReader(f):
   if int(t['order']) not in used:continue
   path=ROOT/t['file']
   assert path.exists()
   out.append(dict(t,local=str(path)))
 assert len(out)==len(used)
 write(O/'sources.tsv',out)
def compressed(path,data):
 with gzip.open(str(path)+'.gz','wt',compresslevel=5,newline='') as f:
  writer=csv.DictWriter(f,fieldnames=data[0],delimiter='\t',lineterminator='\n')
  writer.writeheader()
  writer.writerows(data)
def main():
 data=list(segments(edition()))
 seen=exposure()
 scores=[];ss=[]
 sources({r.s for r,p,segs in data})
 for k in (15,'book',10,20):
  print(k,flush=True)
  out,copies,fakes=measure(data,k,seen)
  scores+=summarize(out)
  ss+=swapscore(fakes)
  write(O/f'{k}-sites.tsv',out)
  compressed(O/f'{k}-copies.tsv',copies)
  write(O/f'{k}-swap.tsv',fakes)
  write(O/'scores.tsv',scores)
  write(O/'swaps.tsv',ss)
if __name__=='__main__':main()

from make import *
from collections import Counter,defaultdict
from statistics import median
import re
def table(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter='\t'))
def rect(r):return tuple(int(r[q]) for q in ('x0','y0','x1','y1'))
def env(rs):
 a,b,c,d=zip(*(rect(r) for r in rs));return min(a),min(b),max(c),max(d)
def union(pairs):
 out=[]
 for x,t in sorted(pairs):
  if out and x<=out[-1][1]:out[-1][1]=max(out[-1][1],t)
  else:out.append([x,t])
 return out
def seed(rs):
 return [r for r in rs if r['status'] in ['ink','isolated','unreadable']]
def linescore(a,b):
 # Sum of shared widths of close-height boxes. Test every span pair, retaining many-to-many divisions.
 hits=[]
 for u in seed(a):
  x,y,t,v=rect(u)
  for w in seed(b):
   l,k,h,j=rect(w)
   dx=min(t,h)-max(x,l);dy=min(v,j)-max(y,k)
   if dx>0 and dy>0 and abs((y+v-k-j)/2)<=38 and dy>=.35*min(v-y,j-k):
    hits.append((max(x,l),min(t,h)))
 return sum(b-a for a,b in union(hits))
def match(a,b):
 scores={(i,j):linescore(a[i],b[j]) for i in a for j in b}
 out=[];unmatched=set(b)
 for i in a:
  if b:
   j=max(b,key=lambda j:scores[i,j])
   if scores[i,j]>=10 and max(a,key=lambda k:scores[k,j])==i:
    out.append((i,j,scores[i,j]));unmatched.remove(j);continue
  out.append((i,'',0))
 for j in sorted(unmatched):out.append(('',j,0))
 return out
def collect(partial=False):
 groups=defaultdict(lambda:defaultdict(lambda:defaultdict(list)));targets={};allrows=[];files=[];tasks=[]
 for i in range(1,11):
  d=f'r{i:02}'
  for batch in 'ABCDEFG':
   p=Path(d)/batch
   schedule=read(p.with_suffix('.csv'))
   for pos,obj in enumerate(schedule,1):
    tasks.append([d,batch,pos,obj['id'],obj['scan'],obj['view']]);targets[obj['id']]=obj
   if partial and not p.with_suffix('.tsv').exists():continue
   rr=table(p.with_suffix('.tsv'));seen=set()
   for r in rr:
    tid=r['line'][:3];groups[tid][d][r['line']].append(r);seen.add(tid)
    allrows.append(r)
   if not partial:
    assert seen==set(r['id'] for r in schedule),(p,seen)
    assert p.with_suffix('.md').stat().st_size>0
   files.append([d,'/root/'+d,'low','inherited','resumed',batch,len(schedule),len(rr),sum(bool(r['gap_px']) for r in rr),'preceding increasing x',p.with_suffix('.csv'),p.with_suffix('.md'),p.with_suffix('.tsv')])
 return groups,targets,allrows,files,tasks
if __name__=='__main__':
 groups,targets,rr,files,tasks=collect(True)
 for tid,D in sorted(groups.items()):
  if len(D)!=2:continue
  a,b=[D[d] for d in sorted(D)]
  ms=match(a,b);z=[(i,j) for i,j,n in ms if not n and seed(a.get(i,[])+b.get(j,[]))]
  if z:print(tid,'unmatched',z,'paired',[(i,j,n) for i,j,n in ms if n])

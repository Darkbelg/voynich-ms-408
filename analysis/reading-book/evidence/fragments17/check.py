"""Sensitivity to G13 site groupings and independent reserve test."""
from .test import *
from .control import summary
import csv
def reserve(data,k):
 one,two,pairs,segs,targets=build(data,k)
 held={leaf(s) for s in RESERVE}
 c=Counter();s=Counter();p=Counter()
 for w,vals in one.items():c[w]=sum(leaf(r.s) not in held for r,*_ in vals)
 for w,vals in two.items():
  for r,*_,h in vals:
   if leaf(r.s) not in held:s[w,h]+=1
 for z,vals in pairs.items():
  for scan,d in vals:
   if leaf(scan) not in held:p[z,d>=k]+=1
 out=[]
 for r,u,d,a,i,b in targets:
  if r.s not in RESERVE:continue
  w=tuple(map(full,u[a:b]));h=i-a;z=w[h-1:h+1]
  L,R=w[:h],w[h:]
  x,y=c[w],s[w,h]
  tag='none' if x+y==0 else 'tie' if x==y else 'split' if x<y else 'mixed' if y else '1' if x==1 else '2_3' if x<4 else '4plus'
  out.append(dict(cut=k,scan=r.s,row=r.n,left=u[i-1].ink,right=u[i].ink,L=h,R=b-i,gap=d[i],joined=int(d[i]<k),prediction=tag,whole=x,split=y,tight=p[z,0],wide=p[z,1],both_halves=int(c[L] and c[R]>0)))
 return [t for t in summary(out,k) if t['panel']=='reserve']
def flatten(w):
 return tuple(g for f in w for g in f.split('+'))
def pool(data,k):
 one,two,pairs,segs,targets=build(data,k)
 c=defaultdict(list);z=defaultdict(list)
 for w,vals in one.items():c[flatten(w)].extend(vals)
 for w,vals in two.items():
  for t in vals:z[flatten(w),len(flatten(w[:t[-1]]))].append(t)
 out=[]
 for row,L,R in windows(data,k):
  w=flatten(L+R);h=len(flatten(L))
  for kind,vals in [('whole',c[w]),('split',z[w,h])]:
   for r,u,d,a,b,*rest in vals:
    if leaf(r.s)==leaf(row['scan']):continue
    actual=tuple(map(full,u[a:b]))
    out.append(dict(cut=k,left=row['left'],right=row['right'],scan=r.s,row=r.n,kind=kind,same=int(actual==L+R),first=u[a].ink,last=u[b-1].ink,form=' '.join(actual),gaps=' '.join(map(str,d[a:b+1])),box=box(u[a:b])))
 return out
def verify(data):
 scans=set()
 for r,p,segs in data:scans.add(r.s)
 with (ROOT/'analysis/dictionary/10-review/corpus/sources.csv').open() as f:
  src=[t for t in csv.DictReader(f) if int(t['order']) in scans]
 for t in src:
  p=ROOT/t['file']
  assert p.exists() and p.stat().st_size==int(t['bytes'])
  t['local']=str(p)
 write(OUT/'sources.tsv',src)
 rows=list(table(OUT/'targets.tsv')); m=list(table(OUT/'copies.tsv'))
 for t in rows:
  v=[q for q in m if q['cut']==t['cut'] and q['target']==t['left']]
  for code in ('whole','split','complex'):
   assert sum(q['kind']==code for q in v)==int(t[code])
  assert sum(q['kind']=='shift' for q in v)==sum(int(t[code]) for code in ('minus','plus','other'))
def main():
 data=list(segments(edition()))
 verify(data)
 write(OUT/'pooled.tsv',pool(data,15))
 scores=[]
 for k in (15,10,20):scores+=reserve(data,k)
 write(OUT/'reserve.tsv',scores)
if __name__=='__main__':main()

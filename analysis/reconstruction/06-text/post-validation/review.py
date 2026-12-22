from register import *
from collections import defaultdict, Counter
import sys
def estimates(p):
 out={}
 for line in open(p):
  s,*v=map(int,line.split())
  assert len(v)==len(bodies[s])
  for n,a in enumerate(v,1):out[s,n]=safe[s][0]+2*(a-60)
 return out
left=estimates('starts.txt')
right=estimates('limits.txt')
def account(r):
 p=Path('readers')/r/'spans.tsv'
 with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
def box(row):
 return tuple(int(row[k]) for k in ('x0','y0','x1','y1'))
def rowsets(r):
 sets=defaultdict(list)
 for t in account(r):
  if t['line'].isnumeric():sets[int(t['scan']),int(t['line'])].append(box(t))
 return sets
if __name__=='__main__':
 for r in sys.argv[1:]:
  sets=rowsets(r)
  a=account(r)
  print(r,len(a),Counter(t['status'] for t in a),Counter(t['scan'] for t in a if t['gap_px']),Counter(s for s,n in sets))
  for k,bs in sets.items():
   s,n=k
   if k not in left:print('outside',s,n);continue
   x,y,X,Y=bs[0];X=bs[-1][2];l=x-left[k];h=X-right[k]
   if abs(l)>38 or abs(h)>45 or not y<=bodies[s][n-1]<Y:print(s,n,l,h,x,X,y,Y,bodies[s][n-1])

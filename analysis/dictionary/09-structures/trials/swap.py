from cards import *
from retrieval.build import describe
import numpy as np
pool=dict(eligible(80,350,40,120))
rows=defaultdict(list)
for (n,k),r in pool.items():
 rows[n,r['zone'],r['guide'],r['line']].append(r)
cases=[]
for (n,z,g,line),rs in rows.items():
 rs.sort(key=lambda r:r['uv'][0])
 pairs=[(l,r) for l,r in zip(rs,rs[1:]) if int(r['id'].split('.')[1])==int(l['id'].split('.')[1])+1 and 0<=r['uv'][0]-l['uv'][2]<=60]
 if pairs and pairs[0][1]!=pairs[-1][0] and len(pairs)>1:
  cases.append((n,z,g,*pairs[0],*pairs[-1]))
print(len(cases),len(set(r[0]for r in cases)),flush=True)
sizes=(55,35,0)
vectors=defaultdict(list)
src=None
for n,z,g,*boxes in cases:
 if src!=z:
  im=Image.open(A/zones[z]['view']).convert('L');src=z
 for j,r in enumerate(boxes):
  x,y,u,v=r['uv']
  for s in sizes:
   patch=im.crop((x,y,u,v) if not s else (x,y,x+s,v) if j%2 else (u-s,y,u,v))
   feature=describe(patch)
   assert feature is not None
   vectors[s].append(feature)
scans=np.repeat([r[0] for r in cases],2)
def nearest(x,y):
 means=[]
 for i in range(0,len(x),128):
  scores=x[i:i+128]@x.T
  assert np.isfinite(scores).all()
  scores[abs(scans[i:i+128,None]-scans)<5]=-1
  idx=np.argpartition(-scores,9,axis=1)[:,:10]
  means.append(y[idx].mean(axis=1))
 return np.vstack(means)
def compare(x,y):
 diff=(x[::2]-x[1::2])*(y[::2]-y[1::2])
 return np.sign(diff.sum(axis=1))*.5+.5
def delta(a,b,c,d):
  return abs(a-d)+abs(c-b)-abs(a-b)-abs(c-d)
if __name__=='__main__':
 result={}
 with np.errstate(all='ignore'):
  for s in sizes:
   vec=np.stack(vectors[s]);l,r=vec[::2],vec[1::2]
   result['forward'+str(s)]=compare(nearest(l,r),r)
   result['reverse'+str(s)]=compare(l,nearest(r,l))
   result['direct'+str(s)]=compare(l,r)
 result['width']=.5+.5*np.sign([delta(*map(width,t[3:]))for t in cases])
 with open(T/'swaps.csv','w') as f:
  w=csv.writer(f);w.writerow(['scan','zone','guide','left1','right1','left2','right2',*result])
  for i,(n,z,g,*boxes) in enumerate(cases):w.writerow([n,z,g,*[r['id']for r in boxes],*[v[i] for v in result.values()]])
 with open(T/'by-scan.csv','w') as f:
  w=csv.writer(f);w.writerow(['scan','trials',*result])
  for n in range(1,214):
   if not dev(n):continue
   mask=scans[::2]==n;w.writerow([n,mask.sum(),*[v[mask].sum()for v in result.values()]])
  for k,v in result.items():
   print(k, v.sum(),Counter(v), Counter(np.sign((v[scans[::2]==n]-.5).sum())for n in set(scans)))

"""After seeing scores. Keep exact guides and positions. Compare with non-neighbours."""
from swap import *
def pair_fit(x,y,offset=0):
 dest=np.arange(len(y))^offset
 out=[]
 for start in range(0,len(x),128):
  stop=min(len(x),start+128);j=np.arange(start,stop)
  with np.errstate(all='ignore'): sims=x[j]@x.T
  assert np.isfinite(sims).all()
  sims[(abs(scans[j,None]-scans)<5) | (j[:,None]%2!=np.arange(len(x))%2)]=-1
  idx=np.argpartition(-sims,9,axis=1)[:,:10]
  out.append(y[dest[idx]].mean(axis=1))
 return compare(np.vstack(out),y)
out={}
vec=np.stack(vectors[55])
l,r=vec[::2],vec[1::2]
for name,x,y in [('forward',l,r),('reverse',r,l)]:
 out[name]=pair_fit(x,y)
 out[name+'Far']=pair_fit(x,y,1)
def shape(r):
 x,y,u,v=r['uv'];return [width(r),height(r),y,v]
geometry=np.asarray([shape(r)for c in cases for r in c[3:]])
for k,label in enumerate(['width','height','top','bottom']):
 a=geometry[:,k].reshape(-1,4)
 out[label]=.5+.5*np.sign(delta(*a.T))
def whitespace(c):
 _,z,g,a,b,d,e=c
 return min(b['uv'][0]-a['uv'][2],e['uv'][0]-d['uv'][2])
def interior(c):
 n,z,g,a,b,d,e=c
 return int(a['id'].split('.')[1])>1 and (n,e['line']+'.'+str(int(e['id'].split('.')[1])+1)) in pool
with open(T/'controls.csv','w') as f:
 w=csv.writer(f);w.writerow(['scan','zone','guide','minimum','interior',*out])
 for i,c in enumerate(cases):w.writerow([*c[:3],whitespace(c),int(interior(c)),*[v[i]for v in out.values()]])
for mask in [np.ones(len(cases),bool),np.array([interior(c)for c in cases]),np.array([whitespace(c)>=15 for c in cases])]:
 print('controls',sum(mask),{k:float(v[mask].sum()) for k,v in out.items()})

"""Exploratory 47a check, after noticing a dark centre. Raw pixels.
Compare four actual arm profiles, fit outside centre, predict inside."""
from crossings import raw,sites,write,np,product
from math import erf,sqrt
def fit():
 # Separable Gaussian convolution of opaque rectangles. Each arm has own
 # effective width and centre, common blur and ink contrast within capture.
 # 25 transverse samples per profile, 3 pixels averaged along the stroke.
 t=np.arange(-12,13)
 params=np.array(list(product(np.arange(4,21,.5),np.arange(-3,3.01,.5))))
 w=params[:,0,None];offset=params[:,1,None]
 signs=[('47a',code) for code in ('006','001','007')]
 fits=[];data=[]
 for name,b in signs:
  pts=sites[name][1]; a=raw('47r',b)
  bg=np.median([np.median(a[v-1:v+2,u-1:u+2]) for u,v in pts[5:]])
  x,y=pts[0]; obs=1-np.median(a[y-1:y+2,x-1:x+2])/bg
  arms=[]
  for j,(u,v) in enumerate(pts[1:5]):
   s=a[v-12:v+13,u-12:u+13].astype(float)
   arms.append(1-(s[:,11:14].mean(1) if j<2 else s[11:14].mean(0))/bg)
  arms=np.array(arms)
  for i,q in enumerate(t):
   data.append(dict(site=name,band=b,coordinate=q,**dict(zip('LRUD',np.round(arms[:,i],4)))))
  cand=[]
  for sigma in np.arange(1,6.1,.25):
   def F(z):return .5*np.vectorize(erf)(z/(sqrt(2)*sigma))
   model=F(t-offset+w/2)-F(t-offset-w/2)
   for c in np.arange(.3,1.001,.01):
    err=np.mean((arms[:,None,:]-c*model)**2,axis=2)
    ix=err.argmin(axis=1)
    rmse=sqrt(err[np.arange(4),ix].mean())
    # Approximate orthogonal crossing of two constant-width strips,
    # averaging opposite widths. Upper bound anywhere is c.
    wh,wv=params[ix,0].reshape(2,2).mean(1)
    ph,pv=[erf(v/(2*sqrt(2)*sigma)) for v in [wh,wv]]
    pred=c*(ph+pv-ph*pv)
    cand.append((rmse,c,sigma,wh,wv,pred))
  best=min(cand)
  for subset,sel in [('best',best),('c_at_least_centre',min(s for s in cand if s[1]>=obs)),('centre_within_0.01',min(s for s in cand if abs(s[-1]-obs)<=.01))]:
   fits.append(dict(site=name,band=b,fit=subset,observed=round(obs,4),
      **dict(zip(['arm_rmse','ink_contrast','sigma','bar_width','shaft_width','predicted_centre'],np.round(sel,4)))))
 write('profiles',data);write('blur',fits)
if __name__=='__main__':fit()

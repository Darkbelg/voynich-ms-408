from setup import *
import sys
import numpy as np
from itertools import groupby
def tracks():
 for line in open('tracks.txt'):
  if line.startswith('#'):continue
  kind,*vs=line.split()
  if len(kind)==2:
   name=kind;H=int(vs[0]);i=0
  else:
   i+=1
   yield name,i,kind,H,np.array([tuple(map(int,v.split(','))) for v in vs])*2

def points(v):
 s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(v,axis=0),axis=1))]
 xy=np.array([np.interp(np.arange(s[-1]),s,c) for c in v.T])
 tang=np.gradient(xy,axis=1)
 normal=tang[::-1]*np.array([[-1],[1]])
 return xy, normal

def box(coords,offset):
 p=coords.reshape(2,-1)
 return [*(p.min(axis=1)+offset),*(p.max(axis=1)+offset+1)]
def runs(a):
 return np.where(np.diff(np.r_[False,a,False]))[0].reshape(-1,2)
def rect(p,n,H):
 return np.rint(p[:,None,:]+n[:,None,:]*np.arange(-2*H,2*H+1)[None,:,None]).astype(int)
def widthtest(t):
 # A nearly vertical continuation may slope or curve, require ink in each intervening strip.
 return int(all((b.sum(axis=0)>=2).any() for b in np.array_split(t,3)))
def emit(file,rows):
 with open(file+'.csv','w') as f:
  w=csv.writer(f);w.writerows(rows)
if __name__=='__main__':
 mode=sys.argv[1] if len(sys.argv)>1 else 'base'
 assert mode in ('base','smooth','above','below')
 cov=[['id','track','type','H','x0','y0','x1','y1','centre_samples','central_samples','TIFF_polyline']]
 rows=[['id','track','type','H','x0','y0','x1','y1','s0','s1','state','px','ratio','mid_x','mid_y','edge','Ldown','Rdown','Lup','Rup','contrast','weak_px','strong_px','local_pitch','reader']]
 for name,group in groupby(tracks(),lambda t:t[0]):
  r=next(r for r in register if r['id']==name)
  im=Image.open('../'+r['context']).convert('RGB')
  a=np.array(im)[:,:,1].astype(float)
  if mode=='smooth':
   a=sum(np.roll(a,(dy,dx),axis=(0,1)) for dy in (-1,0,1) for dx in (-1,0,1))/9
  off=np.array([int(r['crop_'+k+'0']) for k in 'xy'])
  lo,hi=[np.array([int(r[k+j]) for k in 'xy'])-off for j in '01']
  g=ImageDraw.Draw(im);g.rectangle((*lo,*hi),outline='red')
  for _,i,kind,H,v in group:
   p,n=points(v)
   p=p+n*{'above':-3,'below':3}.get(mode,0)
   central=np.all((p.T>=lo)&(p.T<hi),axis=1)
   grid=rect(p,n,H)
   y=grid[1];x=grid[0]
   strip=a[y,x]
   z=np.arange(-2*H,2*H+1)/H
   body=abs(z)<=.63
   cov.append([name,i,kind,H,*box(grid[:,body,:],off),len(x[0]),sum(central),' '.join('%d,%d'%tuple(u+off) for u in v)])
   src=strip[body]
   knots=np.arange(0,len(p[0])+64,64)
   def level(q):
    return np.interp(np.arange(len(p[0])),knots,[np.percentile(src[:,max(0,k-100):k+100],q) for k in knots])
   bg=level(77)
   contrast=bg-level(5)
   cut=np.clip(.45*contrast,21,52)
   def ink(delta):
    return bg-strip>=cut+delta
   def project(delta):
    # At least two dark pixels in band. Reject isolated columns.
    count=ink(delta)[body].sum(axis=0)
    return (count>=2)&(np.convolve(count>=2,np.ones(3),mode='same')>=2)
   mask=ink(0)
   occ=project(0)
   variants=[project(d) for d in (-7,7)]
   gaps=runs(~occ)
   for state,parts in [('occupied',runs(occ)),('clear',gaps)]:
    for l,t in parts:
     m=(l+t-1)//2
     if not central[l:t].any():continue
     edge='outside-mid' if not central[m] else ('partial' if not central[l:t].all() else 'in')
     if not l or t==len(occ):edge='end'
     extras=['']*4;var=['',''];pitch=''
     if state=='clear':
      if l>=H and t+H<=len(occ):
       extras=[widthtest(mask[:,sl][(z*sign>=.70)&(z*sign<=1.37)]) for sign in [1,-1] for sl in [slice(l-H,l),slice(t,t+H)]]
      for j,alt in enumerate(variants):
       if alt[m]:var[j]=0
       else:
        pre=np.flatnonzero(alt[:m]);post=np.flatnonzero(alt[m:])
        var[j]=int(post[0]+m-pre[-1]-1) if len(post) and len(pre) else 'open'
      local=gaps[abs(gaps.mean(axis=1)-m)<H*12].mean(axis=1)
      if len(local)>2:pitch=round(float(np.median(np.diff(local))),1)
     rows.append([name,i,kind,H,*box(grid[:,body,l:t],off),l,t,state,t-l,round((t-l)/H,3),*np.rint(p[:,m]+off).astype(int),edge,*extras,round(contrast[m],1),*var,pitch,'lead'])
     if state=='clear':
      g.line([tuple(pt) for pt in p[:,l:t].T],fill='cyan',width=3)
   g.line([tuple(u) for u in v],fill='blue',width=1)
   g.text(tuple(v[0]),str(i),fill='red',stroke_width=1,stroke_fill='white')
  if mode=="base":im.resize((im.width//2,im.height//2)).save('maps/'+name+'t.jpg',quality=94)
 if mode=='base':
  emit('coverage',cov);emit('map',rows)
 else:
  from score import measure,summary
  a=measure([dict(zip(rows[0],map(str,r))) for r in rows[1:]])
  print(mode,summary([r for r in a if r['type']=='p']))
  if mode=='smooth':
   print([(r['id'],r['mid_x'],r['px']) for r in a if r['track']=='1' and any(r['id']==d and abs(int(r['mid_x'])-x)<40 for d,x in [('A1',1070),('D1',628),('E1',1920),('E4',880),('D3',930)])])

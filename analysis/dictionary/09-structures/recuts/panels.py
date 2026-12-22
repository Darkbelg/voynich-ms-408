"""Sample the unpadded Yale original in the local orientation of each earlier view."""
from pathlib import Path
import sys,random
import numpy as np
from PIL import Image,ImageDraw
T=Path(__file__).resolve().parent
sys.path.insert(0,str(T.parent))
from build_maps import *
O=(A/'../01-orientation').resolve()
sys.path.insert(0,str(O))
from geometry import to_source
zones={r['id']:r for r in read(O/'all/regions.csv',',')}
offsets={r['id']:int(r['u_offset']) for r in read(O/'all/rings.csv',',')}
boxes={(int(n),r['id']):r for n,rs in json.load(open(D/'maps.json')).items() for r in rs}
def addr(r):return int(r['scan']),r['box']
def setup():
 status={addr(r):int(r['exposure_warning'])for r in read(T/'start.csv',',')}
 candidates=[]
 for r in read(D/'outlines/observations.csv',','):
  candidates.append((*addr(r),r['profile'][-1],r['second'][-1:],'profile'))
 for r in read(D/'turns/observations.csv',','):
  candidates.append((*addr(r),{'ok':'K','cut':'F','art':'I','?':'?'}[r['condition']],'','turn'))
 flags=[];control=[]
 for n,k,a,b,t in candidates:
  assert n not in (2,207,208) and not any(g<=n<=g+5 for g in (37,83,127,145,178,195))
  if status[n,k]:continue
  (control if a=='K'and b in ('','K') else flags).append((n,k,a,b,t))
 rng=random.Random(408902)
 rng.shuffle(flags);rng.shuffle(control)
 selected=flags+control[:4320-len(flags)]
 assert len(set(r[:2]for r in selected))==len(selected)==4320
 print(len(flags),'warnings',4320-len(flags),'controls',flush=True)
 def place(r):
  b=boxes[r[:2]];x,y,u,v=b['b']
  return r[0],(v+y)//110,x,y
 return sorted(selected,key=place)
def size(b):
 l,t,r,d=b.get('uv',b['b'])
 return (d-t,r-l) if b.get('turn',0)%180 else (r-l,d-t)
def source(b,x,y):
 # Local (0,0) is the original top left of the window as displayed.
 if 'zone'in b:
  z=b['zone'];l,t,*_=b['uv']
  return to_source(zones[z],l+x+offsets.get(z,0),t+y)
 l,t,r,d=b['b']
 return {0:(l+x,t+y),90:(l+y,d-x),180:(r-x,d-y),270:(r-y,t+x)}[b.get('turn',0)%360]
def footprint(b,rect):
 l,t,r,d=rect
 a=np.linspace(l,r,max(2,int((r-l)/10))) if zones.get(b.get('zone'),{}).get('kind')=='ring' else np.array([l,r])
 x,y=source(b,np.r_[a,a[::-1]],np.repeat([t,d],len(a)))
 return np.stack((x,y),axis=1).round(2).tolist()
def tile(im,b,w,h,scale):
 # Rotate or unwrap the original. Use linear interpolation at pixel centres.
 xx=(np.arange(600)-299.5)/scale+w/2
 yy=(np.arange(188)-93.5)/scale+h/2
 x,y=source(b,*np.meshgrid(xx,yy))
 x-=.5;y-=.5
 a=np.floor(x).astype('int32');c=np.floor(y).astype('int32')
 dx=(x-a)[...,None].astype('float32');dy=(y-c)[...,None].astype('float32')
 outside=(a<0)|(c<0)|(a+1>=im.shape[1])|(c+1>=im.shape[0])
 a=np.clip(a,0,im.shape[1]-2);c=np.clip(c,0,im.shape[0]-2)
 values=(im[c,a]*(1-dx)+im[c,a+1]*dx)*(1-dy)+(im[c+1,a]*(1-dx)+im[c+1,a+1]*dx)*dy
 values[outside]=[232,232,232]
 return Image.fromarray(values.round().astype('uint8'))
def build():
 last=None
 with open(T/'key.csv','w')as f:
  wr=csv.writer(f);wr.writerow('sheet item scan box prior second layer width height scale original source'.split())
  for i,(n,k,a,c,t)in enumerate(setup()):
   if n!=last:
    with Image.open(D/pages[n-1]['file'])as inp:im=np.asarray(inp.convert('RGB'))
    last=n
   j=i//18+1;idx=i%18
   if idx==0:
    page=Image.new('RGB',(1260,1746),'#f8f6ef');d=ImageDraw.Draw(page)
   b=boxes[n,k];w,h=size(b);s=min(1.,475/w,108/h)
   l=idx//9*630+27;top=idx%9*194+3
   page.paste(tile(im,b,w,h,s),(l,top));d.text((l-24,top+86),str(idx+1),fill='#171a15')
   for p in (1,-1):
    for q in (1,-1):
     x=l+300+p*(round(w*s/2)+2);y=top+94+q*(round(h*s/2)+2)
     d.line([(x-8*p,y),(x,y),(x,y-8*q)],fill='#ce1111',width=2)
   wr.writerow([j,idx+1,n,k,a,c,t,w,h,round(s,6),','.join(map(str,b['b'])),f'../index.html#map/{n}/{k}'])
   if idx==17:
    page.save(T/f'sheets/{j}.jpg',quality=96,subsampling=0)
    if j%30==0:print(j,flush=True)
if __name__=='__main__':build()

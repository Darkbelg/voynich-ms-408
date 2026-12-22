"""Static footprint sensitivity, not a reconstruction of actual pen timing.
All lengths in Yale pixels. Ellipse swept exactly over polygonal segments,
thresholded after 4x4 area sampling. 'spread' enlarges each semiaxis."""
from crossings import write, Image, ImageDraw, page, np, product
from math import radians,cos,sin
S=4
def draw(paths,angle,spread,size=(110,64),taper=False):
 W,H=size
 z=np.zeros((H*S,W*S),bool)
 a=radians(angle)
 for path in paths:
  for i,(p,q) in enumerate(zip(path,path[1:])):
   # When requested only, reduce contact progressively as the pen travels.
   scale=1-.7*(i+.5)/(len(path)-1) if taper else 1
   b=3.75*scale+spread; h=.9*scale+spread
   x,y=p;u,v=q
   l=max(0,int((min(x,u)-b-1)*S));r=min(W*S,int((max(x,u)+b+1)*S))
   t=max(0,int((min(y,v)-b-1)*S));k=min(H*S,int((max(y,v)+b+1)*S))
   X=(np.arange(l,r)[None,:]+.5)/S-x;Y=(np.arange(t,k)[:,None]+.5)/S-y
   def project(A,B):return (A*cos(a)+B*sin(a))/b,(B*cos(a)-A*sin(a))/h
   U,V=project(X,Y);du,dv=project(u-x,v-y)
   f=np.clip((U*du+V*dv)/max(1e-10,du**2+dv**2),0,1)
   z[t:k,l:r]|=(U-du*f)**2+(V-dv*f)**2<=1+1e-10  # roundoff at an exact tangent
 return z.reshape(H,S,W,S).mean((1,3))
def arc(x,y,rx,ry,angle=0):
 a=radians(angle);seq=[]
 for t in np.linspace(0,2*np.pi,65):
  u=rx*cos(t);v=ry*sin(t);seq.append((x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a)))
 return seq
def slants(xs):
 e=xs[-1]
 paths=[[(x-4,33),(x+4,51)] for x in xs]
 paths[-1]+=[(e+8,52),(e+14,48),(e+17,42),(e+18,31),(e+16,23),(e+11,16),(e+2,12),(e-7,11),(e-17,14),(e-20,20)]
 return paths
def arch(gap):
 return [[(19,50),(88,50)],[(44,50-gap),(47,45-gap),(50,42-gap),(55,39-gap),(61,39-gap),(65,42-gap),(67,46-gap),(66,50-gap)]]
def loop(rx,ry):
 return [[(30,53),(30,17)],[(46,53),(46,27),(46,21)],[(30,27),(46,27)],arc(53,19,rx,ry,39)]
def runs(v):
 q=np.diff(np.r_[0,v.astype(int),0]);return list(zip(np.where(q==1)[0],np.where(q==-1)[0]))
def metric(label,z):
 m=z>=.5
 if label.startswith('legs'):
  # Include descending part of return, but stop before its ascending side.
  return len(runs(m[42,:legs[label][-1]+10]))
 if label.startswith('loop'):return int(not m[19,53])
 if label.startswith('gap'):return int(len(runs(m.any(axis=1)))==2)
legs={'legs47-1b':[19.5,41.5,63.5,79],'legs47-3b':[19.5,40,64],'legs47-2':[19.5,38.5,53.5,72],'legsClose':[19,29,39,49]}
cases={'loopSmall':loop(4,8),'loopWide':loop(9,11),'gap3':arch(3),'gap18':arch(18),**{label:slants(xs) for label,xs in legs.items()}}
def tile(z,k):
 return Image.fromarray(np.uint8(249-198*z)).resize((z.shape[1]*k,z.shape[0]*k),Image.Resampling.NEAREST)
def main():
 rows=[]
 for label,paths in cases.items():
  for a,s in product(range(0,180,15),[0,1,2.25]):
   z=draw(paths,a,s); rev=draw([p[::-1] for p in paths[::-1]],a,s)
   rows.append(dict(case=label,angle=a,spread=s,score=metric(label,z),
     reversed_pixel_difference=int(np.sum(z!=rev)),area=z.sum()))
 write('nib',rows)
 for label in cases:
  print(label,[(s,[t['score'] for t in rows if t['case']==label and t['spread']==s]) for s in [0,1,2.25]])
 # An exact replacement of an existing vertex by lift and restart.
 route=legs['legs47-1b'];p=slants(route)[-1]
 tests=[]
 for mode,paths in [('reverse',[p[::-1]]),('split',[p[:5],p[4:]])]:
  for taper in [False,True]:
   dif=abs(draw([p],0,0,taper=taper)-draw(paths,0,0,taper=taper))
   tests.append(dict(mode=mode,taper=taper,changed_pixels=np.sum(dif>0),absolute_area_difference=dif.sum()))
 write('order',tests)
 plate()
def plate():
 out=Image.new('RGB',(1410,1594),'white');d=ImageDraw.Draw(out)
 def label(x,y,t,k=18):d.text((x,y),t,'#20313a',font_size=k)
 label(20,10,'What changes when only the pen changes?',32)
 label(21,62,'Same paths within each row. Elliptical tip 7.5 by 1.8 px. Angles clockwise from horizontal. Spread added to each radius.',20)
 options=[(0,0),(45,0),(120,0),(0,2.25),(120,2.25)]
 for i,(a,s) in enumerate(options):label(235+232*i,111,f'{a}°   +{s} px',20)
 for j,(name,paths) in enumerate(cases.items()):
  y=149+j*151
  label(18,y+28,['Tight upper loop','Wide upper loop','3 px separation','18 px separation','47r row 1b','47r row 3b','47r row 2','Compressed control'][j],20)
  label(18,y+63,['centre may fill','centre stays open','gap may close','gap stays open','4 incl. both ends','3 incl. both ends','4 incl. both ends','10 px pitch'][j],16)
  for i,(a,s) in enumerate(options):out.paste(tile(draw(paths,a,s),2),(227+232*i,y))
 label(18,1381,'Direction control',20);label(18,1412,'Same returning path',16)
 p=slants(legs['legs47-1b'])[-1]
 for i,(text,q,t) in enumerate([('Forward',[p],False),('Reverse',[p[::-1]],False),('Split at bend',[p[:5],p[4:]],False),('Taper forward',[p],True),('Taper reverse',[p[::-1]],True)]):
  label(238+232*i,1360,text,18);out.paste(tile(draw(q,0,0,taper=t),2),(227+232*i,1393))
 label(20,1540,'Models only. Slant positions use Yale transects. Loop and arch sizes are illustrative. Taper is imposed, not inferred.',18)
 out.save('nib.png')
if __name__=='__main__':main()

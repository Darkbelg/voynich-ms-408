from collect import *
S=C/'seams'
def cases():
 eligible=set(selected())
 groups=defaultdict(list)
 for (n,k),b in boxes.items():
  if (n,k) in eligible and 'zone'in b:groups[n,b['zone'],b['guide']].append(b)
 old={(int(r['scan']),r['left'],r['right']):r['strength']for r in table(D/'outlines/crossings.csv')}
 loc={addr(r):int(r['id']) for r in table(M/'key.csv')}
 pairs=[]
 for (n,z,g),bs in sorted(groups.items()):
  for a,b in zip(bs,bs[1:]):
   x=a['uv'][2];u=b['uv'][0];gap=u-x
   y=round((a['uv'][1]+a['uv'][3]+b['uv'][1]+b['uv'][3])/4)
   i=len(pairs);k=a['id'];l=b['id']
   why='skipped' if b['proposal']!=a['proposal']+1 else 'outside'if not 0<=gap<=80 else ''
   yield dict(scan=n,zone=z,guide=g,left=k,right=l,one=loc[n,k],two=loc[n,l],x=x,u=u,y=y,gap=gap,weak=int(a['weak']or b['weak']),kind=zones[z]['kind'],strength=old.get((n,k,l),''),skip=why)
def render(im,b,x,y):
 xx=np.arange(238)-118.5+x
 yy=np.arange(110)-54.5+y
 x,y=source(b,*np.meshgrid(xx,yy))
 x-=.5;y-=.5
 a=np.floor(x).astype('int32');c=np.floor(y).astype('int32')
 dx=(x-a)[...,None].astype('float32');dy=(y-c)[...,None].astype('float32')
 outside=(a<0)|(c<0)|(a+1>=im.shape[1])|(c+1>=im.shape[0])
 a=np.clip(a,0,im.shape[1]-2);c=np.clip(c,0,im.shape[0]-2)
 values=(im[c,a]*(1-dx)+im[c,a+1]*dx)*(1-dy)+(im[c+1,a]*(1-dx)+im[c+1,a+1]*dx)*dy
 values[outside]=[232,232,232]
 return Image.fromarray(values.round().astype('uint8'))
if __name__=='__main__':
 allcases=list(cases())
 write('seams/omitted.csv',[r for r in allcases if r['skip']])
 rows=[r for r in allcases if not r['skip']]
 print(len(rows),flush=True)
 last=None
 for i,r in enumerate(rows):
  n=r['scan'];b=boxes[n,r['left']]
  j=i//70+1;o=i%70
  if last!=n:
   with Image.open(D/pages[n-1]['file'])as inp:im=np.asarray(inp.convert('RGB'))
   last=n
  if not o:
   panel=Image.new('RGB',(1300,1596),'#f8f6ef');pen=ImageDraw.Draw(panel)
  x=(r['x']+r['u'])//2-b['uv'][0];y=r['y']-b['uv'][1]
  l=260*(o//14)+20;t=114*(o%14)+2
  panel.paste(render(im,b,x,y),(l,t))
  pen.text((l-18,t+48),str(o+1),fill='#272820')
  for a in (r['x'],r['u']):
   at=a-(r['x']+r['u'])//2+l+119
   for v,d in [(t,10),(t+109,-10)]:pen.line([(at,v),(at,v+d)],fill='#ce1111',width=2)
  r.update(sheet=j,item=o+1,source=save(footprint(b,(x-119,y-55,x+119,y+55))),link=f"../../index.html#seam/{i+1}")
  if o==69 or i==len(rows)-1:
   panel.save(S/f'sheets/{j}.jpg',quality=97,subsampling=0)
 write('seams/key.csv',rows)
 with open(S/'work.txt','w')as f:
  for i in range(10):print(f'a{i}',*range(i+1,j+1,10),file=f)
  for i in range(2):print(f'b{i}',*range(3+6*i,j+1,12),file=f)

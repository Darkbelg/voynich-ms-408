from prepare import *
from PIL import ImageDraw
import numpy as np
samples=[];tiles=[]
for line in Path('samples.txt').read_text().splitlines():
 n,key,u,v=line.split();x,y=int(u),int(v)
 t=next(r for r in read('regions.csv') if r['scan']==n and r['region']==key)
 im=Image.open(t['file'])
 a,b=x-int(t['x0']),y-int(t['y0'])
 data=np.asarray(im.convert('L'))[b-5:b+6]
 def ends(cut):
  mask=(data<cut).sum(axis=0)>=2
  if mask[a]:return None
  l,r=np.flatnonzero(mask[:a]),np.flatnonzero(mask[a+1:])
  if not l.size or not r.size:return None
  return int(l[-1]+1+x-a),int(r[0]+x+1)
 widths={}
 for c in (125,150,170):
  e=ends(c);widths['width_'+str(c)]=e[1]-e[0] if e else ''
 e=ends(150)
 if not e:print('blocked',line);continue
 L,R=e
 samples.append(dict(scan=n,region=key,x0=L,y0=y-5,x1=R,y1=y+6,**widths))
 tile=Image.new('RGB',(480,116),'white');origin=(L+R)//2-240
 tile.paste(im.crop((origin-int(t['x0']),b-44,origin+480-int(t['x0']),b+45)),(0,22))
 d=ImageDraw.Draw(tile);d.text((0,0),f'{n} [{L},{R}) y{y}   {R-L} px',fill='black',font_size=15)
 for z in [L-origin,R-origin]:
  for j in [47,72]:d.line((z,j,z,j+12),fill='red')
 tiles.append(tile)
write('samples.csv',samples)
sheet=Image.new('RGB',(1440,116*((len(tiles)+2)//3)),'white')
for i,t in enumerate(tiles):sheet.paste(t,(i%3*480,i//3*116))
sheet.save('gap-check.png')

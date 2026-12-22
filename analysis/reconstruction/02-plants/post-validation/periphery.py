from prepare import *
from PIL import ImageFilter,ImageDraw
import numpy as np
# Context-only search for thin high contrast strokes outside the lead sites.
rectangles=read('regions.csv')
zones={69:(110,134,2450,3630),70:(507,176,2720,3580),79:(100,154,2450,3580),80:(390,136,2740,3560),87:(114,142,2440,3560),88:(530,145,2740,3430)}
out=[]
Path('search').mkdir(exist_ok=True)
for f in read('sources.csv'):
 n=f['order'];original=Image.open(f['local']);W,H=original.size
 gray=original.convert('L');lum=np.asarray(gray,dtype='int16')
 env=np.asarray(gray.filter(ImageFilter.BoxBlur(12)),dtype='int16')
 r,g,b=map(lambda a:np.asarray(a,dtype='int16'),original.split())
 x,y,X,Y=zones[int(n)];mask=np.zeros((H,W),bool);mask[y:Y,x:X]=True
 for z in rectangles:
  if z['scan']==n:
   x,y,X,Y=map(int,[z[k] for k in ('x0','y0','x1','y1')]);mask[y:Y,x:X]=False
 m=mask&(lum<151)&(env>161)&(env-lum>38)&(r>=g-1)&(g>=b-3)&(r-b<58)
 heat=np.pad(m,((1,0),(1,0))).cumsum(0,dtype='int32').cumsum(1,dtype='int32')
 h,w=65,84
 a=heat[h:,w:]-heat[h:,:-w]-heat[:-h,w:]+heat[:-h,:-w]
 board=Image.new('RGB',(6*236,5*197),'white');pen=ImageDraw.Draw(board)
 for j in range(30):
  v,u=map(int,np.unravel_index(a.argmax(),a.shape));score=int(a[v,u])
  if score<4:break
  i=j%6*236;k=j//6*197
  board.paste(original.crop((u-74,v-53,u+158,v+118)),(i,k+20))
  pen.text((i,k),f'{j+1}  {u} {v}   {score}',font_size=14,fill='black')
  for x in [i+73,i+158]:
   for y in [k+72,k+138]:pen.rectangle((x-1,y-1,x+1,y+1),fill='#ed006b')
  out.append(dict(scan=n,rank=j+1,x0=u,y0=v,x1=u+w,y1=v+h,selected_pixels=score))
  a[max(0,v-102):v+103,max(0,u-138):u+139]=0
 board.save(f'search/{n}.png')
write('periphery.csv',out)

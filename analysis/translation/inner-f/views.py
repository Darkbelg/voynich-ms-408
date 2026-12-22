from pathlib import Path
from PIL import Image,ImageDraw
from math import sin,cos,radians
here=Path(__file__).resolve().parent
photo=Image.open(here.parents[2]/'images/121_67r_1006194.tif')
photo.crop((2700,610,4460,1850)).save(here/'context.png')
settings={'A':(3245,1352,-69),'B':(3371,1151,-39),'C':(3601,1058,-6),'D':(3822,1064,13)}
def original(k,x,y):
 u,v,a=settings[k]
 c,s=cos(radians(a)),sin(radians(a))
 return (round(u+(x-170)*c-(y-90)*s),round(v+(x-170)*s+(y-90)*c))
if __name__=='__main__':
 for k,(u,v,a) in settings.items():
  im=photo.crop((u-240,v-240,u+240,v+240)).rotate(a,resample=Image.Resampling.BICUBIC).crop((70,150,410,330))
  im=im.resize((1700,900))
  d=ImageDraw.Draw(im)
  for x in range(0,340,10):
   d.text((5*x,1),str(x),fill='blue')
   d.text((5*x,886),str(x),fill='blue')
   for y in [0,878]:d.line((5*x,y,5*x,y+21),fill='blue')
  for y in range(10,180,10):
   for x in (0,1670):d.text((x,5*y),str(y),fill='blue')
  im.save(here/(k+'.png'))
if __name__=='__main__':
 for k,(u,v,a) in settings.items():
  photo.crop((u-125,v-125,u+125,v+125)).resize((1000,1000)).save(here/(k+'-original.png'))
if __name__=='__main__':
 pairs=[('A',267),('B',273),('C',210),('C',278),('D',274)]
 out=Image.new('RGB',(800,len(pairs)*415),'white')
 d=ImageDraw.Draw(out)
 for idx,(n,x) in enumerate(pairs):
  d.text((12,415*idx+20),n,fill='black')
  out.paste(Image.open(here/(n+'.png')).crop((5*(x-140),215,5*x,615)),(55,415*idx))
 out.save(here/'ends.png')

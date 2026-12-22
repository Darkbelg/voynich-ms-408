from pathlib import Path
from PIL import Image,ImageDraw
here=Path(__file__).resolve().parent
photo=Image.open(here.parents[2]/'images/121_67r_1006194.tif')
photo.crop((2490,300,4910,2920)).resize((1210,1310)).save(here/'wheel.jpg',quality=97)
for n,box in [('A',(4000,570,4740,1360)),('BC',(2560,1610,3360,2410))]:
 im=photo.crop(box)
 im.save(here/(n+'.png'))
import math
angles={'A':((4394,934),45),'BC':((2950,2010),-135)}
def xy(k,u,v):
 (cx,cy),a=angles[k]
 c,s=math.cos(math.radians(a)),math.sin(math.radians(a))
 return (round(cx+(u-360)*c-(v-180)*s),round(cy+(u-360)*s+(v-180)*c))
for n,(center,angle) in angles.items():
 im=photo.crop((center[0]-450,center[1]-450,center[0]+450,center[1]+450)).rotate(angle,resample=Image.Resampling.BICUBIC).crop((90,270,810,630)).resize((2160,1080))
 d=ImageDraw.Draw(im)
 for i in range(0,720,20):
  for j in [0,1064]:
   d.text((3*i,j),str(i),fill='blue')
 for i in range(0,360,20):
  for j in [0,2130]:
   d.text((j,3*i),str(i),fill='blue')
 im.save(here/(n+'-turned.png'))
for n,rect,ang in [('A',(144,85,586,230),4), ('BC',(142,63,594,291),10)]:
 im=Image.open(here/(n+'-turned.png')).crop(tuple(k*3 for k in rect))
 im=im.rotate(ang,expand=True,resample=Image.Resampling.BICUBIC)
 im.resize((im.width*3//2,im.height*3//2)).save(here/(n+'-detail.png'))
for i,box in [('A',(447,270,1780,736)),('BC',(1270,230,1790,865))]:
 im=Image.open(here/(i+'-turned.png')).crop(box)
 im.resize((im.width*2,im.height*2)).save(here/(i+'-ends.png'))

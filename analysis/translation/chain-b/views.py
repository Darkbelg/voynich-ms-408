from pathlib import Path
from PIL import Image,ImageDraw
here=Path(__file__).resolve().parent
for n,rect,detail in [(12,(390,560,1850,1210),(740,720,1540,1020)),(100,(1060,520,2460,1180),(1400,680,2200,980))]:
 im=Image.open(next((here.parents[2]/'images').glob(str(n).zfill(3)+'_*tif')))
 im.crop(rect).save(here/(str(n)+'.png'))
 s=im.crop(detail).resize((2400,900))
 d=ImageDraw.Draw(s)
 for x in range(0,800,20):
  d.text((3*x,1),str(x+detail[0]),fill='blue')
  d.text((3*x,886),str(x+detail[0]),fill='blue')
  for y in [0,878]:d.line((3*x,y,3*x,y+21),fill='blue')
 for y in range(20,300,20):
  for x in (0,2370):d.text((x,3*y),str(y+detail[1]),fill='blue')
 s.save(here/(str(n)+'-detail.png'))
for n,rect in [(12,(670,712,1560,1008)),(100,(1340,688,2180,975))]:
 im=Image.open(next((here.parents[2]/'images').glob(str(n).zfill(3)+'_*tif')))
 for i,(l,r) in enumerate([(rect[0],(rect[0]+rect[2])//2+45),((rect[0]+rect[2])//2-45,rect[2])]):
  s=im.crop((l,rect[1],r,rect[3])).resize(((r-l)*4,(rect[3]-rect[1])*4))
  d=ImageDraw.Draw(s)
  for x in range(l-l%20+20,r,20):
   d.text((4*(x-l),1),str(x),fill='blue')
   d.text((4*(x-l),s.height-18),str(x),fill='blue')
   for y in [0,s.height-23]:d.line((4*(x-l),y,4*(x-l),y+22),fill='blue')
  s.save(here/(str(n)+'-'+str(i)+'.png'))

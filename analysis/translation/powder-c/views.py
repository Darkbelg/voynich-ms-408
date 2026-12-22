from pathlib import Path
from PIL import Image,ImageDraw
here=Path(__file__).resolve().parent
for n,x,y in [(172,1140,1270),(178,3530,1970),(180,1990,2780)]:
 im=Image.open(next((here.parents[2]/'images').glob(str(n)+'_*tif')))
 im.crop((x-640,y-300,x+640,y+300)).save(here/(str(n)+'.png'))
 s=im.crop((x-240,y-110,x+240,y+110)).resize((1920,880))
 d=ImageDraw.Draw(s)
 for k in range(0,480,10):
  for j in (0,857):
   d.text((4*k,j),str(x+k-240),fill='blue')
   d.line((4*k,j,4*k,j+22),fill='blue')
 for k in range(10,220,10):
  for i in (0,1880):d.text((i,4*k),str(y-110+k),fill='blue')
 s.save(here/(str(n)+'-detail.png'))
 im.thumbnail((1280,920))
 im.save(here/(str(n)+'-page.jpg'),quality=92)
for n,rect in [(172,(865,1180,1385,1320)),(178,(3380,1920,3890,2090)),(180,(1830,2700,2240,2880))]:
 im=Image.open(next((here.parents[2]/'images').glob(str(n)+'_*tif')))
 s=im.crop(rect).resize(((rect[2]-rect[0])*4,(rect[3]-rect[1])*4))
 d=ImageDraw.Draw(s)
 for k in range(0,rect[2]-rect[0],10):
  for j in (0,s.height-18):
   d.text((4*k,j),str(k+rect[0]),fill='blue')
 for k in range(10,rect[3]-rect[1],10):
  for i in (0,s.width-36):d.text((i,4*k),str(rect[1]+k),fill='blue')
 s.save(here/(str(n)+'-edge.png'))

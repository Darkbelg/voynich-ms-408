from pathlib import Path
from PIL import Image,ImageDraw
here=Path(__file__).resolve().parent
for n,x,y in [(13,1080,640),(86,2360,980)]:
 im=Image.open(next((here.parents[2]/'images').glob(str(n).zfill(3)+'_*tif')))
 im.crop((x-640,y-300,min(im.width,x+640),y+300)).save(here/(str(n)+'.png'))
 s=im.crop((x-360,y-130,x+360,y+120)).resize((2160,750))
 d=ImageDraw.Draw(s)
 for k in range(0,720,20):
  for j in (0,727):
   d.text((3*k,j),str(x+k-360),fill='blue')
   d.line((3*k,j,3*k,j+22),fill='blue')
 for k in range(10,250,10):
  for i in (0,2120):d.text((i,3*k),str(y-130+k),fill='blue')
 s.save(here/(str(n)+'-detail.png'))
 im.thumbnail((1280,1450))
 im.save(here/(str(n)+'-page.jpg'),quality=92)
for n,x,y in [(13,900,570),(86,2240,900)]:
 im=Image.open(next((here.parents[2]/'images').glob(str(n).zfill(3)+'_*tif')))
 s=im.crop((x,y,x+400,y+165)).resize((2000,825))
 d=ImageDraw.Draw(s)
 for k in range(0,400,10):
  for j in (0,805):d.text((5*k,j),str(x+k),fill='blue')
 s.save(here/(str(n)+'-cups.png'))
im.crop((400,240,2720,1840)).resize((1740,1200)).save(here/'layout.png')

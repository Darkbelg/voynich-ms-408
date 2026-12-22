from pathlib import Path
from PIL import Image,ImageDraw
here=Path(__file__).resolve().parent
repo=here.parents[2]
areas={'A':(115,(1180,435,1870,720),0),'B':(115,(890,1920,1620,2210),0),'C':(130,(665,1200,1065,1840),-90),'D':(130,(4680,1660,5320,2140),180),'EF':(191,(920,1240,1800,1600),0)}
for key,(scan,box,rotation) in areas.items():
 im=Image.open(next((repo/'images').glob(str(scan)+'_*tif'))).crop(box).rotate(rotation,expand=True)
 im.save(here/(key+'.png'))
 if key in ['C','D']:
  w,h=im.size
  im=im.resize((w*3,h*3))
  d=ImageDraw.Draw(im)
  for x in range(0,w,20):
   d.text((x*3,0),str(box[3 if key=='C' else 2]-x),fill='blue')
   d.text((x*3,h*3-14),str(box[3 if key=='C' else 2]-x),fill='blue')
   d.line((x*3,0,x*3,20),fill='blue')
   d.line((x*3,h*3,x*3,h*3-23),fill='blue')
  for y in range(0,h,20):
   for xx in (0,3*w-31):d.text((xx,y*3),str(box[0]+y if key=='C' else box[3]-y),fill='blue')
  im.save(here/(key+'-grid.jpg'),quality=98)

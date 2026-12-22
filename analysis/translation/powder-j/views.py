from pathlib import Path
from PIL import Image,ImageDraw
here=Path(__file__).resolve().parent
im=Image.open(here.parents[2]/'images/196_111v_1006267.tif')
im.crop((370,830,2250,1470)).save(here/'rows.png')
for name,x,y in [('A',680,980),('B',1180,1060)]:
 s=im.crop((x,y,x+720,y+250)).resize((2160,750))
 d=ImageDraw.Draw(s)
 for k in range(0,720,20):
  for j in (0,727):
   d.text((3*k,j),str(x+k),fill='blue')
   d.line((3*k,j,3*k,j+22),fill='blue')
 for k in range(10,250,10):
  for i in (0,2120):d.text((i,3*k),str(y+k),fill='blue')
 s.save(here/(name+'.png'))
im.thumbnail((1280,920))
im.save(here/'page.jpg',quality=92)
for name,x,y in [('A1',750,1025),('A2',1090,1045),('B1',1230,1110),('B2',1560,1110)]:
 p=Image.open(here.parents[2]/'images/196_111v_1006267.tif').crop((x,y,x+390,y+145)).resize((1950,725))
 d=ImageDraw.Draw(p)
 for k in range(0,390,10):
  for j in (0,705):d.text((5*k,j),str(x+k),fill='blue')
 p.save(here/(name+'.png'))
im=Image.open(here.parents[2]/'images/196_111v_1006267.tif')
im.crop((1433,1125,1625,1215)).resize((1536,720)).save(here/'junction.png')

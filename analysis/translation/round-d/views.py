from pathlib import Path
from PIL import Image,ImageDraw
here=Path(__file__).parent.resolve()
im=Image.open(here/'../../../images/178_100v_and_101r_1006249.tif')
im.crop((2960,1470,5020,2300)).save(here/'rows.png')
for i,x in enumerate((3170,3500,3840,4090)):
 s=im.crop((x,1790,x+380,2000)).resize((1900,1050))
 d=ImageDraw.Draw(s)
 for k in range(0,380,10):
  for j in (0,1030):
   d.text((5*k,j),str(x+k),fill='blue')
   d.line((5*k,j,5*k,j+20),fill='blue')
 for k in range(10,210,10):
  for j in (0,1860): d.text((j,5*k),str(1790+k),fill='blue')
 s.save(here/f'row{i}.png')
im.thumbnail((1900,1200))
im.save(here/'page.jpg',quality=93)
im=Image.open(here/'../../../images/178_100v_and_101r_1006249.tif')
for k,x in enumerate((3370,3580,3690,3870,3990)):
 s=im.crop((x,1810,x+155,1980)).resize((1240,1360))
 s.save(here/f'tip{k}.png')

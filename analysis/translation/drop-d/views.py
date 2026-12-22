from pathlib import Path
from PIL import Image,ImageDraw
here=Path(__file__).parent.resolve()
im=Image.open(here/'../../../images/160_87v_1043429.tif')
im.crop((630,1990,2600,3130)).save(here/'setting.jpg',quality=97)
for i,(x,y) in enumerate([(2150,2430),(1140,2550),(1510,2550),(1840,2470)]):
 s=im.crop((x,y,x+420,y+260)).resize((1680,1040))
 d=ImageDraw.Draw(s)
 for k in range(0,420,10):
  for j in (0,1020):
   d.text((4*k,j),str(x+k),fill='blue')
   d.line((4*k,j,4*k,j+20),fill='blue')
 for k in range(10,260,10):
  for j in (0,1640): d.text((j,4*k),str(y+k),fill='blue')
 s.save(here/f'row{i}.png')
im.thumbnail((1500,1850))
im.save(here/'page.jpg',quality=93)
source=Image.open(here/"../../../images/160_87v_1043429.tif")
for i,(x,y) in enumerate([(2250,2480),(1080,2530),(1310,2570),(1660,2510),(2210,2400),(1770,2510)],4):
 s=source.crop((x,y,x+350,y+230)).resize((1750,1150))
 d=ImageDraw.Draw(s)
 for k in range(0,350,10):
  for j in (0,1130):
   d.text((5*k,j),str(x+k),fill='blue')
   d.line((5*k,j,5*k,j+20),fill='blue')
 for k in range(10,230,10):
  for j in (0,1710): d.text((j,5*k),str(y+k),fill='blue')
 s.save(here/f'row{i}.png')
source.crop((1090,2440,2790,2900)).save(here/'across.png')
source.crop((2340,2415,2760,2790)).resize((1680,1500)).save(here/'right.png')
source.crop((1100,2400,2000,2850)).resize((1800,900)).save(here/'between.png')

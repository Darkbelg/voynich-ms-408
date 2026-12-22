from pathlib import Path
from PIL import Image,ImageDraw
here=Path(__file__).resolve().parent
im=Image.open(here.parents[2]/'images/178_100v_and_101r_1006249.tif')
im.crop((2800,0,7486,2050)).resize((2343,1025)).save(here/'right.jpg',quality=96)
for name,box in [('A',(3780,670,5550,1775)),('B',(5740,60,7420,1120))]:
 im.crop(box).save(here/(name+'.png'))
for name,box in [('Aparts',(4490,795,4840,1300)),('Bparts',(6430,100,7190,490)),('below',(6450,900,7400,1780)),('upper',(5170,120,5860,760)),('edge',(6690,90,7330,1750))]:
 crop=im.crop(box)
 if name in ['Aparts','Bparts']:crop=crop.resize((crop.width*2,crop.height*2))
 crop.save(here/(name+'.png'))
im.crop((3700,1640,5650,1920)).save(here/'line.png')
im.crop((2920,1750,7420,3700)).resize((1800,780)).save(here/'rest.jpg',quality=95)
im.crop((6570,2270,7420,3440)).save(here/'foot.png')
for n,name,box in [(88,'H089',(1950,900,2530,1510)),(164,'H121',(3090,1320,3930,2160)),(107,'H108',(890,50,2390,860))]:
 im=Image.open(next((here.parents[2]/'images').glob(str(n).zfill(3)+'_*tif')))
 im.crop(box).save(here/(name+'.png'))

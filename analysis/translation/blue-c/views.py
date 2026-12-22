from pathlib import Path
from PIL import Image,ImageDraw
here=Path(__file__).parent.resolve()
im=Image.open(here/'../../../images/112_56v_1006185.tif')
im.crop((760,315,2330,900)).save(here/'rows.png')
for i,x in enumerate((830,1320,1780)):
 s=im.crop((x,540,x+540,740)).resize((2160,800))
 d=ImageDraw.Draw(s)
 for k in range(0,540,10):
  for j in (0,780):
   d.text((4*k,j),str(x+k),fill='blue')
   d.line((4*k,j,4*k,j+20),fill='blue')
 for k in range(10,200,10):
  for j in (0,2120): d.text((j,4*k),str(540+k),fill='blue')
 s.save(here/f'row{i}.png')
im.thumbnail((1500,1900))
im.save(here/'page.jpg',quality=93)
im=Image.open(here/'../../../images/112_56v_1006185.tif')
for f,b,z in [('head',(2200,240,2900,1150),1.5),('roots',(1620,2990,2800,3700),1),('pale',(1040,575,1460,705),5),('tip',(1630,585,1830,668),7)]:
 s=im.crop(b)
 s.resize((int(s.width*z),int(s.height*z))).save(here/(f+'.png'))
im=Image.open(here/'../../../images/173_96r_1006244.tif')
im.crop((1370,190,2550,1410)).save(here/'f96r.png')
im=Image.open(here/'../../../images/112_56v_1006185.tif')
im.crop((1340,520,1460,711)).resize((720,1146)).save(here/'triangle.png')

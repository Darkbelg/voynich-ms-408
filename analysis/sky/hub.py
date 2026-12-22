from prepare import *
from math import sin,cos,radians
load('098').crop((565,390,1495,1120)).save('views/numbers.jpg',quality=97)
a=load(123)
out=Image.new('RGB',(800,600),'white');d=ImageDraw.Draw(out)
# 45-degree wedges following A's 10-degree start, every second wedge
for j,mid in enumerate([302.5,32.5,122.5,212.5]):
 for x in range(600):
  t=radians(mid+(x-300)/5)
  for y in range(140):
   r=285-y
   out.putpixel((x+180,150*j+y),a.getpixel((round(5930+sin(t)*r),round(1805-cos(t)*r))))
 d.text((5,150*j+52),['NW  1','NE  2','SE  3','SW  4'][j],fill='black',font_size=27)
 for xx in [367,480,593]:
  d.line((xx,150*j+3,xx,150*j+17),fill='blue',width=2)
  d.line((xx,150*j+123,xx,150*j+138),fill='blue',width=2)
out.save('views/counters.png')

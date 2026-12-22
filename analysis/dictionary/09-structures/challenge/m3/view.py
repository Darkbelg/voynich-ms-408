from PIL import Image,ImageDraw
from csv import DictReader
import sys
groups=[(r["box"],*(int(r[i]) for i in ("x0","y0","x1","y1"))) for r in DictReader(open("../../../08-concordance/mapping/groups.csv")) if r['scan']=='130' and int(r['x0'])<4250]
im=Image.open('../../../../../images/130_71v_and_72r_1006203.tif').crop((0,0,4250,3018)).convert('RGB')
over=im.copy()
d=ImageDraw.Draw(over)
for i,x,y,r,b in groups:
 d.rectangle((x,y,r-1,b-1),outline='#117bff',width=2)
 d.text((x,y),i,fill='#1117b1',stroke_width=1,stroke_fill='#ffffff',font_size=15)
if not sys.argv[1:]:
 over.resize((2125,1509)).save('map.jpg',quality=90)
else:
 for s in sys.argv[1:]:
  a,b,c,e,t,m=map(int,s.split(','))
  (over if m else im).crop((a,b,c,e)).rotate(-t,expand=True).save(s+'.jpg',quality=95)

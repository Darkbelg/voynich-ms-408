from PIL import Image,ImageDraw
from pathlib import Path
import sys
site=sys.argv[1]
k=int(sys.argv[2])
paths=[Path('originals/'+site+'/%04d.jpg'%i) for i in range(int(sys.argv[3]),int(sys.argv[4])+1)]
x=1440//k; y=int(x*1.35)
out=Image.new("RGB",(k*x,y*((len(paths)+k-1)//k)),"white"); draw=ImageDraw.Draw(out)
for i,p in enumerate(paths):
 if not p.exists():continue
 a=Image.open(p)
 a.draft("RGB",(x-5,y-20))
 a.thumbnail((x-5,y-20)); out.paste(a,(i%k*x,i//k*y+18)); draw.text((i%k*x+4,i//k*y),p.stem,fill='black')
out.save('derived/'+site+'-sheet.jpg',quality=90)

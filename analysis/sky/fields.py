from prepare import *
import csv
rows=list(csv.DictReader(open('positions.csv')))
for p in (1,2):
 raw=load(123)
 box=[(200,620,2420,2720),(2470,765,4580,2745)][p-1]
 d=ImageDraw.Draw(raw)
 for r in rows:
  if int(r['panel'])==p:
   x,y=int(r['x']),int(r['y'])
   d.text((x-25,y-108),r['id'],fill='navy',font_size=32)
 raw.crop(box).resize((1550,1460)).save(f'views/p{p}.jpg',quality=95)

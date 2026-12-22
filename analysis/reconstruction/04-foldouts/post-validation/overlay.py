"""Non-evidential inspection aid. Thin line below the midpoint of each filed span."""
from PIL import Image,ImageDraw
from pathlib import Path
import csv,sys
from review import accounts
for scan in sys.argv[1:]:
 meta=next(r for r in csv.DictReader(open('sources/index.csv')) if r['order']==scan)
 with Image.open(Path('../../../..')/meta['file']) as orig:
  im=orig.convert('RGB')
 d=ImageDraw.Draw(im,'RGBA')
 for roster in csv.DictReader(open('sources/pairs.csv')):
  if scan not in (roster['first'],roster['second']):continue
  reader=roster['reader'];a=int(reader)%2;col=(192,0,85,200) if a else (0,81,237,200)
  for path,i,r in accounts(Path('readers',reader),scan):
    x,y,u,v=(int(r[k]) for k in ('x0','y0','x1','y1'))
    h=(y+v)//2+10+a*9
    d.line((x,h,u-1,h),fill=col,width=3)
    d.line((x,h-5,x,h+5),fill=col,width=3)
 im.resize((im.width//2,im.height//2)).save('lead/'+scan+'-audit.png')

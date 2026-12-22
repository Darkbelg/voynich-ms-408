from PIL import Image,ImageDraw
from pathlib import Path
import csv,re
for n,(start,end,ncol,w,h) in enumerate([(1,60,10,160,212),(61,120,10,160,212),(135,154,5,320,425),(155,158,2,810,555),(159,182,5,324,330),(183,206,6,260,350),(207,213,4,270,350),(114,122,3,510,490),(123,134,3,565,425)]):
 out=Image.new('RGB',(ncol*w,((end-start)//ncol+1)*(h+18)),'#222222'); d=ImageDraw.Draw(out)
 for j,i in enumerate(range(start,end+1)):
  a=Image.open('../../inventory/views/%03d.jpg'%i);a.thumbnail((w-2,h))
  x=j%ncol*w;y=j//ncol*(h+18);out.paste(a,(x,y+18));d.text((x,y),str(i),font_size=14)
 out.save('tmp/%d.jpg'%n,quality=91)
for r in csv.DictReader(open('../../inventory/regions.csv')):
 if re.search(r'\bstar(?:[s -]|$)|asterisk',str(r.values()),re.I) and not 121<=int(r['scan'])<=134 and int(r['scan'])<183:print(r['scan'],r['yale_label'],(r['area']+' '+r['observation'])[:145])

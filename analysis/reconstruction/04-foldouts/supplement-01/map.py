from PIL import Image,ImageDraw
from pathlib import Path
import csv
source=Path('../../../..')
split={int(r['scan']) for r in csv.DictReader(open('../../10-checks/split.csv')) if 135<=int(r['scan'])<=158 and r['split']=='development'}
rows=list(csv.DictReader(open('sources/panels.csv')))
assert {int(r['scan']) for r in rows}==split
for j in range(0,len(rows),2):
 sheet=Image.new('RGB',(1700,1050),'white')
 for side,r in enumerate(rows[j:j+2]):
  scan,p=r['scan'],r['panel'];x,y,X,Y=[int(r[k]) for k in ('left','top','right','bottom')]
  with Image.open(source/r['file']) as im:
   pic=im.crop((x,y,X,Y)).convert('RGB').resize(((X-x)//4,(Y-y)//4))
  u=side*850+48;v=36
  sheet.paste(pic,(u,v));d=ImageDraw.Draw(sheet)
  for a in range(x,X,400):d.text((u+(a-x)//4,v-15),str(a),'black')
  for b in range(y,Y,200):d.text((u-34,v+(b-y)//4),str(b),'black')
  d.text((u,2),scan+' '+p,'black')
  for s in csv.DictReader(open('../spans.tsv'),delimiter='\t'):
   if s['scan']==scan and s['panel']==p:
    l,t,h,b=[int(s[k]) for k in ('x0','y0','x1','y1')]
    d.line([(u+(l-x)//4,v+(b-y)//4),(u+(h-x)//4,v+(b-y)//4)],'#ff5577')
 sheet.save('map/%02d.png'%j)

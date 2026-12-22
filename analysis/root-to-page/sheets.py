from PIL import Image,ImageDraw,ImageFont
import csv,random,json,os
from pathlib import Path
os.chdir(Path(__file__).parent)
def read(p):return list(csv.DictReader(open(p)))
scans={r['order']:r for r in read('../../index.csv')}
data={}
for prefix,source,n,w,h in [('X','fragment',24,247,233),('Y','herbal',20,292,364)]:
 rows=read('../plant-label-index/'+source+'.csv')
 random.Random(408).shuffle(rows)
 for i,r in enumerate(rows):
  data[prefix+str(i+1).zfill(3)]=r
json.dump(data,open('key.json','w'))
for s in sorted({r['scan'] for r in data.values()},key=int):
 im=Image.open('../../'+scans[s]['file'])
 for code,r in data.items():
  if r['scan']!=s:continue
  t=im.crop(tuple(int(r[f]) for f in ('left','top','right','bottom')))
  t.thumbnail((1250,1620));t.save(f'crops/{code}.jpg',quality=90)
 im.thumbnail((4000,2200));im.save('context/'+s+'.jpg',quality=84)
for prefix,n,w,h,cols in [('X',24,247,233,6),('Y',20,292,364,5)]:
 keys=[k for k in data if k.startswith(prefix)]
 for j in range(0,len(keys),n):
  page=Image.new('RGB',(cols*w,h*4),'#ededed')
  d=ImageDraw.Draw(page)
  for i,key in enumerate(keys[j:j+n]):
   a=Image.open('crops/'+key+'.jpg');a.thumbnail((w-3,h-22))
   x=i%cols*w;y=i//cols*h
   page.paste(a,(x+(w-a.width)//2,y+20));d.text((x+4,y),key,fill='black',font=ImageFont.truetype('/System/Library/Fonts/Monaco.ttf',16))
  page.save(f'blind/{prefix}{j//n+1}.jpg',quality=90)

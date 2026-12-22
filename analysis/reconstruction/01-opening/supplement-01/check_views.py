import sys
from make import *
from PIL import ImageChops
from collections import defaultdict
images=defaultdict(list)
for i in range(1,11,2):
 for b in sys.argv[1:] or 'ABCDEFG':
  rows=read(f'r{i:02}/{b}.csv')
  assert rows==read(f'r{i+1:02}/{b}.csv')[::-1]
  for w in rows:
   s=int(w['scan']);assert s in dev and (s-1)//12==i//2
   images[s].append(w)
if not sys.argv[1:]:assert set(images)==dev
count=0
for s,ws in images.items():
 with Image.open(root/index[s]['file']) as im:
  for w in ws:
   x,y,t,v=map(int,[w['crop_'+c] for c in ('x0','y0','x1','y1')])
   assert 150<=x<t<=im.width-120 and 60<=y<v<=im.height-70
   if s in (9,23,35):assert x>=220
   if s in (55,57):assert t<=2190
   with Image.open(w['view']) as pr:
    assert pr.size==(t-x+90,v-y+48)
    assert ImageChops.difference(im.crop((x,y,t,v)).convert('RGB'),pr.crop((44,24,t-x+44,v-y+24))).getbbox() is None,w
   count+=1
print(count,'native crops checked',len(images),'sources, reverse paired schedules')

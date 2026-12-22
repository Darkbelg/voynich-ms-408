from pathlib import Path
import sys,random
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from build_maps import *
from PIL import Image,ImageDraw
T=D/'bends'
rows=read(D/'loss/hidden/locations.tsv')
cache={}
for s in ('a','b'):
 order=list(enumerate(rows))
 random.Random(40830+ord(s)).shuffle(order)
 for i,(k,r)in enumerate(order):
  n,x,y=[int(r[f])for f in ('scan','x','y')]
  if n not in cache:cache[n]=Image.open(D/pages[n-1]['file'])
  if i%32==0:sheet=Image.new('RGB',(1456,1952),'#faf7ed')
  j=i%32;l,t=(j%4)*364,(j//4)*244
  tile=cache[n].crop((x-3,y-80,x+154,y+39)).resize((314,238))
  sheet.paste(tile,(l+44,t+2))
  ImageDraw.Draw(sheet).text((l+4,t+110),str(i+1),fill='#171a15')
  rows[k][s]=i+1
  if j==31 or i+1==len(order):sheet.save(T/f'{s}{i//32+1}.png')
with open(T/'key.csv','w')as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)

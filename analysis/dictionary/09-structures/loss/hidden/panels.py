from pathlib import Path
import random,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from build_maps import *
from PIL import Image,ImageDraw
H=D/'loss/hidden'
rows=read(H/'locations.tsv')
cache={}
for i,r in enumerate(rows):
 n,x,y=[int(r[k])for k in ('scan','x','y')]
 if n not in cache:cache[n]=Image.open(D/pages[n-1]['file'])
 frame=cache[n].crop((x-140,y-88,x+73,y+30))
 ImageDraw.Draw(frame).rectangle((101,0,137,117),fill='#b0b7b2')
 r['context']=frame
 r['inside']=cache[n].crop((x-43,y-36,x,y+7)).resize((129,129))
 r['source']=i+2
for field,seed,w,h,nx,ny in [('context',40801,263,128,4,8),('inside',40802,179,142,6,7)]:
 order=list(rows);random.Random(seed).shuffle(order)
 for i,r in enumerate(order):
  j=i%(nx*ny)
  if j==0:sheet=Image.new('RGB',(nx*w,ny*h),'#fbf8ee')
  x,y=(j%nx)*w,j//nx*h
  sheet.paste(r[field],(x+42,y+4))
  ImageDraw.Draw(sheet).text((x+4,y+h//2),str(i+1),fill='#171a15')
  r[field]=i+1
  if j+1==nx*ny or i==len(rows)-1:
   sheet.crop((0,0,nx*w,y+h)).save(H/f'{field}{i//(nx*ny)}.png')
with open(H/'key.csv','w')as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
print(len(rows))

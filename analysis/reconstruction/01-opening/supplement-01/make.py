from pathlib import Path
from PIL import Image,ImageDraw
import csv,hashlib
root=Path('../../../..')
def read(p):
 with open(p) as f:return list(csv.DictReader(f))
split={int(r['scan']):r['split'] for r in read('../../10-checks/split.csv') if 1<=int(r['scan'])<=60}
dev={s for s in split if split[s]=='development'}
assert set(range(1,61))-dev=={7,8,21,22,33,34,59,60}
index={int(r['order']):r for r in read(root/'index.csv') if int(r['order']) in dev}
panel={int(r['scan']):r['panel'] for r in read(root/'inventory/panels.csv') if int(r['scan']) in dev}
def write(p,header,rows):
 with open(p,'w') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(header.split());w.writerows(rows)
def make(batch):
 work={i:[] for i in range(1,6)}
 for j,line in enumerate(open(batch+'.txt'),1):
  if not line.strip():continue
  s,x,y,t,v=map(int,line.split());assert s in dev
  assert 150<=x<t<=int(index[s]['width'])-120 and 90<=y<v<=int(index[s]['height'])-80
  if s in [9,23,35]:assert x>=220
  if s in [55,57]:assert t<=2190
  name=batch+f'{j:02}';a=x;b=max(60,y-100);c=t;d=min(int(index[s]['height'])-70,v+100)
  if batch=='D':b=max(b,y-50);d=min(d,v+35)
  im=Image.open(root/index[s]['file']).crop((a,b,c,d))
  o=Image.new('RGB',(c-a+90,d-b+48),'white');o.paste(im,(44,24));q=ImageDraw.Draw(o)
  for X in range((a+49)//50*50,c,50):
   for Y in [4,d-b+29]:q.text((X-a+31,Y),str(X),fill='black')
   for Y in [19,d-b+24]:q.line((X-a+44,Y,X-a+44,Y+4),fill='black')
  for Y in range((b+24)//25*25,d,25):
   for X in [3,c-a+50]:q.text((X,Y-b+17),str(Y),fill='black')
  for Y in [y,v]:
   for X in [0,c-a+44]:q.line((X,Y-b+24,X+43,Y-b+24),fill='red',width=2)
  p='views/'+name+'.png';o.save(p)
  work[(s-1)//12+1].append([name,s,panel[s],x,y,t,v,p,a,b,c,d])
 for i,rs in work.items():
  for rid in (2*i-1,2*i):
   write(f'r{rid:02}/{batch}.csv','id scan panel x0 y0 x1 y1 view crop_x0 crop_y0 crop_x1 crop_y1',rs if rid%2 else rs[::-1])
if __name__=='__main__':
 import sys
 for b in sys.argv[1:]:make(b)

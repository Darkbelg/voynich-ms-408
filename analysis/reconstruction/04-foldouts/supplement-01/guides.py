"""Navigation only. Preserve the lead's image-based row hints and optional local ink anchor."""
from PIL import Image,ImageDraw
from pathlib import Path
import csv,numpy as np
from collections import defaultdict
panels={(r['scan'],r['panel']):r for r in csv.DictReader(open('sources/panels.csv'))}
hints=defaultdict(list)
for s in open('fields.txt'):
 if s.startswith('#'):continue
 n,p,f,x,X,a,*ys=s.split()
 for j,y in enumerate(ys):
  m=panels[n,p]
  hints[n,p].append((f+'-%02d'%(j+1),int(x),int(X),int(a),int(m['top'])+4*(int(y)-36)))
out=[]
for k,fields in hints.items():
 n,p=k;r=panels[k];path=Path('../../../..')/r['file']
 with Image.open(path) as pic:
  l,t,u,b=map(int,[r[i] for i in ('left','top','right','bottom')])
  gray=np.array(pic.crop((l,t,u,b)).convert('L'))
 for seq,(name,x,X,a,y) in enumerate(fields,1):
  # Look for the nearest substantial dark trace around this particular coordinate only.
  # A point is not a segmentation, a line boundary, or evidence that the whole strip contains text.
  x0=max(x,a-160);x1=min(X,a+160)
  ink=gray[y-21-t:y+22-t,x0-l:x1-l]
  yy,xx=np.nonzero(ink<135)
  if len(xx)<10:
   xx0=yy0='';state='check location'
  else:
   i=np.argmin(((xx+x0-a)/4)**2+(yy-21)**2)
   xx0=int(xx[i]+x0);yy0=int(yy[i]+y-21);state='guide only'
  out.append([n,p,seq,name,a,y,x,X,xx0,yy0,state])
with open('row-guides.csv','w') as f:
 w=csv.writer(f);w.writerow('scan panel sequence section hint_x hint_y search_left search_right near_dark_x near_dark_y status'.split());w.writerows(out)
print(len(out),'guides',sum(r[-1]=='check location' for r in out),'without anchor')

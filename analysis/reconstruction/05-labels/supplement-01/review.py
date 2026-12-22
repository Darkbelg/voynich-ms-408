"""Plot recorded boxes for finding the next actual runs only. Never segment the ink."""
import sys
from local import *
from collections import defaultdict
records=defaultdict(list)
for f in [Path('../spans.tsv'),Path('lead/spans.tsv'),*sorted(Path('.').glob('r??/?.tsv'))]:
 for r in read(f):
  records[r['panel']].append((box(r),0 if f.parent==Path('..') else 3 if r['reader']=='lead' else 1+int(r['reader'][1:])%2))
Path('maps').mkdir(exist_ok=True)
bands=read('../bands.csv')
for p,m in panels.items():
 s=int(m['scan']);z=[box(r) for r in bands if r['panel']==p]
 if len(sys.argv)>1 and not int(sys.argv[1])<=s<=int(sys.argv[2]):continue
 x,y,X,Y=safe(p);y=max(y,min(b[1] for b in z));Y=min(Y,max(b[3] for b in z))
 with Image.open(source(s)) as im:
  t=im.crop((x,y,X,Y)).convert('RGB');t.thumbnail((1280,1450))
 draw=ImageDraw.Draw(t,'RGBA');a=t.width/(X-x);b=t.height/(Y-y)
 for (l,u,L,U),k in records[p]:
  draw.rectangle(((l-x)*a,(u-y)*b,(L-x)*a,(U-y)*b),fill=[(70,80,100,65),(255,145,20,90),(0,123,238,93),(200,20,140,105)][k])
 for i in range(-x%500,X-x,500):
  draw.line([(i*a,0),(i*a,t.height)],fill=(180,20,20,65));draw.text((i*a,0),str(i+x),fill='red')
 for j in range(-y%250,Y-y,250):
  draw.line([(0,j*b),(t.width,j*b)],fill=(180,20,20,65));draw.text((0,j*b),str(j+y),fill='red')
 t.save(f'maps/{s}_{p}.jpg',quality=90)

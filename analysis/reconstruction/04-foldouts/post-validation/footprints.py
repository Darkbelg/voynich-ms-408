"""Native image coverage boundaries. Background and adjacent leaves included as coordinates only."""
import csv
from pathlib import Path
with open('footprints.csv','w') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['scan','reader','x0','y0','x1','y1','native_context'])
 for src in csv.DictReader(open('sources/index.csv')):
  n=src['order'];width,height=int(src['width']),int(src['height'])
  for a in csv.DictReader(open('sources/pairs.csv')):
   if n not in (a['first'],a['second']):continue
   name=a['reader'];folder=Path('readers')/name
   crops={p:tuple(map(int,p.stem.split('_')[1:])) for p in folder.glob(n+'_*.png') if 'context' not in p.name}
   ys=sorted({0,height}|{v for c in crops.values() for v in c[1::2]})
   for y,b in zip(ys,ys[1:]):
    active={p:c for p,c in crops.items() if c[1]<=y and c[3]>=b}
    xs=sorted({0,width}|{v for c in active.values() for v in c[::2]})
    for x,u in zip(xs,xs[1:]):
     files=[str(p) for p,c in active.items() if c[0]<=x and c[2]>=u]
     w.writerow([n,name,x,y,u,b,'|'.join(sorted(files)) or 'overview only'])

import csv,hashlib
from pathlib import Path
from PIL import Image,ImageDraw
def read(f):
 with open(f,encoding='utf-8-sig') as file:return list(csv.DictReader(file,delimiter='\t' if str(f).endswith('.tsv') else ','))
def save(f,h,rs):
 with open(f,'w',encoding='utf-8') as file:
  w=csv.writer(file,delimiter='\t' if str(f).endswith('.tsv') else ',',lineterminator='\n');w.writerow(h.split());w.writerows(rs)
dev={int(r['scan']) for r in read('../../10-checks/split.csv') if r['split']=='development' and 159<=int(r['scan'])<=182}
assert dev==set(range(159,183))-{173,174}
panels={p['panel']:p for p in read('../navigation.csv') if int(p['scan']) in dev}
sources={int(r['scan']):r for r in read('../sources.csv') if int(r['scan']) in dev}
def box(r):return tuple(int(r[k]) for k in ('x0','y0','x1','y1'))
def intersect(a,b):
 x,y,X,Y=max(a[0],b[0]),max(a[1],b[1]),min(a[2],b[2]),min(a[3],b[3])
 return (x,y,X,Y) if x<X and y<Y else None
def area(b):return (b[2]-b[0])*(b[3]-b[1]) if b else 0
def source(s):return Path('..')/sources[s]['local_tiff']
def safe(p):
 r=panels[p];s=int(r['scan'])
 return {172:(505,320,2580,1470),175:(280,140,2460,3590),171:(520,410,2490,1120),181:(285,393,2780,3190)}.get(s,tuple(int(r[k]) for k in ('left','top','right','bottom')))
if __name__=='__main__':
 cov={int(r['scan']):r for r in read('../coverage.csv') if int(r['scan']) in dev}
 rem=read('../remaining.tsv');bands=read('../bands.csv')
 for s in sorted(dev):
  assert hashlib.sha256(source(s).read_bytes()).hexdigest()==sources[s]['sha256']
  assert sum(area(box(r)) for r in rem if int(r['scan'])==s)==int(cov[s]['outside_pair_px2'])
  with Image.open(source(s)) as im:
   for p in cov[s]['panels'].split():
    z=[box(r) for r in bands if r['panel']==p]
    x,y,X,Y=safe(p); y=max(y,min(b[1] for b in z));Y=min(Y,max(b[3] for b in z))
    t=im.crop((x,y,X,Y)).convert('RGB');t.thumbnail((1000,900));a=t.width/(X-x);b=t.height/(Y-y)
    draw=ImageDraw.Draw(t,'RGBA')
    for r in rem:
     if r['panel']!=p:continue
     l,u,L,U=box(r);draw.rectangle(((l-x)*a,(u-y)*b,(L-x)*a,(U-y)*b),fill=(255,255,255,5))
    for r in read('../spans.tsv'):
     if r['panel']!=p:continue
     l,u,L,U=box(r);draw.rectangle(((l-x)*a,(u-y)*b,(L-x)*a,(U-y)*b),fill=(20,60,220,75))
    for i in range(-x%500,X-x,500):
     draw.line([(i*a,0),(i*a,t.height)],fill=(180,20,20,85));draw.text((i*a,0),str(i+x),fill='red')
    for j in range(-y%250,Y-y,250):
     draw.line([(0,j*b),(t.width,j*b)],fill=(180,20,20,85));draw.text((0,j*b),str(j+y),fill='red')
    t.save(f'lead/{s}_{p}.jpg',quality=90)

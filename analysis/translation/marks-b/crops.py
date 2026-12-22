"""Reproduce the ordinary colour details of scan 125 from the archived TIFF."""
import csv
from hashlib import sha256
from pathlib import Path
from PIL import Image

out=Path(__file__).resolve().parent
root=out.parents[2]
with (root/'index.csv').open() as f:
    page=next(row for row in csv.DictReader(f) if row['order']=='125')
path=root/page['file']
assert sha256(path.read_bytes()).hexdigest()==page['sha256']
a=Image.open(path)
b=a.copy()
b.thumbnail((1200,1550))
b.save(out/'page.png')
a.crop((940,780,2450,2190)).save(out/'context.png')
a.crop((1450,1220,2060,1685)).resize((1830,1395),0).save(out/'detail.png')
from PIL import ImageDraw

# s along line from (1510,1625), t across line. Distances in original pixels.
import math
co=math.cos(math.radians(31))
si=math.sin(math.radians(31))
for j,(left,right) in enumerate([(-40,300),(270,640)]):
    k=5
    i=a.transform(((right-left)*k,150*k), Image.Transform.AFFINE,
                  (co/k,si/k,1510+left*co-75*si,-si/k,co/k,1625-left*si-75*co))
    d=ImageDraw.Draw(i)
    for s in range(left,right,5):
        x=(s-left)*k
        d.line((x,21,x,28 if s%10 else 40),fill='black')
        d.line((x,i.height-21,x,i.height-28 if s%10 else i.height-40),fill='black')
        if not s%10:
            d.text((x-9,6),str(s),fill='black')
            d.text((x-9,i.height-19),str(s),fill='black')
    for t in range(-60,61,10):
        y=(t+75)*k
        d.text((2,y-5),str(t),fill='black')
        d.text((i.width-22,y-5),str(t),fill='black')
    i.save(out/f'strip{j}.png')
# Affine close-ups for counting. Shift the along-band distance by 0.36 t, so oblique cross-strokes stand closer to vertical.
for j,(left,right) in enumerate([(-10,188),(165,375),(350,580)]):
    k=8
    i=a.transform(((right-left)*k,113*k), Image.Transform.AFFINE,
                  (co/k,(si-.36*co)/k,1510+left*co-65*(si-.36*co),-si/k,(co+.36*si)/k,1625-left*si-65*(co+.36*si)))
    d=ImageDraw.Draw(i)
    for s in range(left,right,5):
        x=(s-left)*k
        d.line((x,21,x,28 if s%10 else 40),fill='black')
        d.line((x,i.height-21,x,i.height-28 if s%10 else i.height-40),fill='black')
        if not s%10:
            d.text((x-9,6),str(s),fill='black')
            d.text((x-9,i.height-19),str(s),fill='black')
    for t in range(-60,45,10):
        y=(t+65)*k
        d.text((2,y-5),str(t),fill='black')
        d.text((i.width-22,y-5),str(t),fill='black')
    i.save(out/f'count{j}.png')
for j,(x,y,X,Y) in enumerate([(1800,1270,2010,1480),(1500,1460,1800,1650)]):
    k=6 if j==0 else 5
    i=a.crop((x,y,X,Y)).resize(((X-x)*k,(Y-y)*k),0)
    d=ImageDraw.Draw(i)
    for s in range(x,X,10):
        d.text(((s-x)*k-10,0),str(s),fill='black')
        d.text(((s-x)*k-10,i.height-18),str(s),fill='black')
    for t in range(y,Y,10):
        d.text((0,(t-y)*k-5),str(t),fill='black')
        d.text((i.width-25,(t-y)*k-5),str(t),fill='black')
    i.save(out/f'native{j}.png')

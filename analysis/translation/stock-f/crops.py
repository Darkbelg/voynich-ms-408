from PIL import Image,ImageDraw
from pathlib import Path
import hashlib,csv
out=Path(__file__).resolve().parent
root=out.parents[2]
with (root/'index.csv').open() as f:
    r=next(r for r in csv.DictReader(f) if r['order']=='140')
path=root/r['file']
assert hashlib.sha256(path.read_bytes()).hexdigest()==r['sha256']
a=Image.open(path)
b=a.copy()
b.thumbnail((1200,1500))
b.save(out/'page.png')
a.crop((800,2180,2700,3210)).save(out/'context.png')
for x in [1250,1600,1950]:
    box=(x,2510,x+410,2740)
    k=4
    i=a.crop(box)
    j=Image.new('RGB',(i.width*k+64,i.height*k+44),'white')
    j.paste(i.resize((i.width*k,i.height*k),0),(32,22))
    d=ImageDraw.Draw(j)
    for s in range(box[0],box[2],10):
        t=32+(s-box[0])*k
        for yy in (4,j.height-20):
            d.text((t-11,yy),str(s),fill='black')
        d.line((t,16,t,21),fill='black')
        d.line((t,j.height-22,t,j.height-17),fill='black')
    for s in range(box[1],box[3],10):
        t=22+(s-box[1])*k
        d.text((2,t-6),str(s),fill='black')
        d.line((26,t,31,t),fill='black')
    j.save(out/f'{x}.png')
for name,box in [('pair',(1150,2520,1650,2700)),('bar',(1625,2535,1835,2680))]:
    t=3 if name=='pair' else 6
    a.crop(box).resize(((box[2]-box[0])*t,(box[3]-box[1])*t),0).save(out/f'{name}.png')

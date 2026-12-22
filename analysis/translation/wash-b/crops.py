"""Reproduce ordinary Yale colour details. Edge ticks are original TIFF coordinates."""
from PIL import Image,ImageDraw
from pathlib import Path
import csv, hashlib
out=Path(__file__).resolve().parent
root=out.parents[2]
boxes=[[141,1751,2210,1903,2313],[148,919,876,1059,954],[102,1190,782,1351,915],[105,961,2567,1122,2675]]
with (root/'index.csv').open() as f:
    rows={int(r['order']):r for r in csv.DictReader(f)}
for n,x,y,X,Y in boxes:
    r=rows[n]
    p=root/r['file']
    assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
    a=Image.open(p)
    b=a.copy()
    b.thumbnail((900,1000))
    b.save(out/f'{n}-page.png')
    a.crop((x-650,y-400,X+650,Y+400)).save(out/f'{n}-context.png')
    box=(x-70,y-42,X+70,Y+42)
    k=5
    i=a.crop(box)
    j=Image.new('RGB',(i.width*k+64,i.height*k+44),'white')
    j.paste(i.resize((i.width*k,i.height*k),0),(32,22))
    d=ImageDraw.Draw(j)
    for s in range(box[0],box[2]):
        if s%10:continue
        t=32+(s-box[0])*k
        for yy in (4,j.height-20):
            d.text((t-11,yy),str(s),fill='black')
        d.line((t,16,t,21),fill='black')
        d.line((t,j.height-22,t,j.height-17),fill='black')
    for s in range(box[1],box[3]):
        if s%10:continue
        t=22+(s-box[1])*k
        d.text((2,t-6),str(s),fill='black')
        d.line((26,t,31,t),fill='black')
    j.save(out/f'{n}-detail.png')
for n,box in [(141,(1570,2100,1985,2385)),(148,(850,760,1175,1020))]:
    a=Image.open(root/rows[n]['file'])
    i=a.crop(box)
    i.resize((i.width*3,i.height*3),0).save(out/f'{n}-rows.png')

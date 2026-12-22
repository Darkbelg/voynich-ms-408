from pathlib import Path
import csv
from PIL import Image,ImageDraw,ImageOps
import numpy as np
root=Path(__file__).resolve().parents[2]
ms=root/'multispectral'
def read(p):
    with open(p) as f: return list(csv.DictReader(f))
def write(p,rows):
    with open(p,'w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=list(rows[0]))
        out.writeheader();out.writerows(rows)
ys={int(r['order']):r for r in read(root/'index.csv')}
def yale(i):return Image.open(root/ys[i]['file'])
def path(r):return ms/r['folio']/r['group']/r['file']
manifest=read(ms/'lazarus.csv')
def ready(r):
    p=path(r)
    return p.is_file() and p.stat().st_size==int(r['bytes'])
if __name__=='__main__':
    img=Image.new('RGB',(1400,1490),'white')
    for j,i in enumerate([3,17,33,51,93,127,128,129,167,181,182,206]):
        x=j%4*350;y=j//4*495
        img.paste(ImageOps.contain(yale(i),(348,465)),(x,y+20))
        ImageDraw.Draw(img).text((x,y),str(i)+' '+ys[i]['yale_label'],'black')
    img.save('selection.jpg',quality=93)

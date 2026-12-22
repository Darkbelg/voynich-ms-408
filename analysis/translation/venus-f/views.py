from pathlib import Path
from PIL import Image,ImageDraw
from math import *
import hashlib,csv
H=Path(__file__).parent.resolve()
ROOT=H.parents[2]
file=ROOT/'images/121_67r_1006194.tif'
def original():
    with (ROOT/'index.csv').open() as f:r=next(r for r in csv.DictReader(f) if r['order']=='121')
    assert file==ROOT/r['file'] and hashlib.sha256(file.read_bytes()).hexdigest()==r['sha256']
    return Image.open(file)
if __name__=='__main__':
    img=original()
    img.resize((int(img.width/3),img.height//3)).save(H/'full.png')
cx,cy=3674,1483
angles=[-8,20,52,79,107,144,172,205,235,261,286,319]
def frame(k):
    angle=radians(angles[k-1])
    c,s=cos(angle),sin(angle)
    return c,s
def yale(k,x,y):
    c,s=frame(k)
    x,y=x-360,y-1240
    return round(cx+x*c-y*s),round(cy+x*s+y*c)
def shown(k,x,y):
    c,s=frame(k)
    x,y=x-cx,y-cy
    return round(360+x*c+y*s),round(1240-x*s+y*c)
def rotated(img,k):
    c,s=frame(k)
    return img.transform((720,845), Image.Transform.AFFINE,(c,-s,cx-360*c+1240*s,s,c,cy-360*s-1240*c),Image.Resampling.BICUBIC)
def margins(pic,k):
    dest=Image.new('RGB',(800,905),'white')
    dest.paste(pic,(40,30))
    d=ImageDraw.Draw(dest)
    for x in range(0,720,20):
        u=x+40
        d.line((u,23,u,29),fill='black')
        d.line((u,875,u,881),fill='black')
        if x%40==0:
            for v in [10,882]:d.text((u-7,v),str(x),fill='black')
    for y in range(0,845,20):
        v=y+30
        for u in [33,760]:d.line((u,v,u+6,v),fill='black')
        for u in [11,768]:d.text((u,v-6),str(y),fill='black')
    d.text((0,0),f'S{k:02d}',fill='black')
    return dest
if __name__=='__main__':
    for k in range(1,13):
        margins(rotated(img,k),k).save(H/f's{k:02}.png')
    for k in range(1,13,2):
        pic=Image.new('RGB',(1600,905),'white')
        pic.paste(Image.open(H/f's{k:02}.png'),(0,0))
        pic.paste(Image.open(H/f's{k+1:02}.png'),(800,0))
        pic.save(H/f'p{k}.png')
short=[(255,539,380,652),(203,479,372,575),(245,563,505,698),(268,550,492,692),
       (250,500,597,625),(280,524,502,650),(220,402,582,570),(156,395,585,545),
       (240,532,408,682),(204,448,470,591),(220,559,490,688),(143,433,573,581)]
if __name__=='__main__':
    for n in range(0,12,3):
        a,b=1360,1350
        pic=Image.new('RGB',(a,b),'white')
        d=ImageDraw.Draw(pic)
        for j in range(3):
            k=n+j+1
            x0,y0,x1,y1=short[k-1]
            im=Image.open(H/f's{k:02}.png').crop((40+x0,30+y0,40+x1,30+y1))
            z=min(3,int(403/(y1-y0)))
            pic.paste(im.resize((im.width*z,im.height*z),Image.Resampling.NEAREST),(40,25+450*j))
            d.text((0,450*j),f'S{k:02}',fill='black')
            for x in range(0,im.width,20):d.text((40+x*z,450*j),str(x+x0),fill='black')
            for y in range(0,im.height,20):d.text((0,25+y*z+450*j),str(y+y0),fill='black')
        pic.save(H/f'd{n+1}.png')

"""Fresh crops from original TIFF, calibrated in image pixels."""
from pathlib import Path
import math,csv,hashlib
from PIL import Image,ImageDraw,ImageFont
D=Path(__file__).resolve().parent
R=D.parents[2]
with (R/'index.csv').open() as f:index=next(r for r in csv.DictReader(f) if r['order']=='121')
P=R/index['file']
windows={'A':(3933,1085,4114,1316,51),'B':(4080,1321,4163,1507,81),'C':(4011,1543,4141,1737,111),'D':(3775,1775,4003,1945,141)}
def save(filename,cols,records):
    with (D/(filename+'.tsv')).open('w') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n');out.writerow(cols.split());out.writerows(records)
def transform(name):
    x,y,r,b,angle=windows[name];t=math.radians(angle)
    c=math.cos(t);s=math.sin(t)
    return c,-s,(x+r)/2-150*c+100*s,s,c,(y+b)/2-150*s-100*c
def orig(name,i,j):
    a,b,u,c,d,v=transform(name)
    return round(a*i+b*j+u),round(c*i+d*j+v)
def local(name,x,y):
    a,b,u,c,d,v=transform(name)
    return round(a*(x-u)+c*(y-v)),round(b*(x-u)+d*(y-v))
def crop(im,name,scale,box):
    a,b,u,c,d,v=transform(name)
    l,t,r,h=box
    return im.transform(((r-l)*scale,(h-t)*scale),Image.Transform.AFFINE,(a/scale,b/scale,u+l*a+t*b,c/scale,d/scale,v+l*c+t*d),Image.Resampling.BICUBIC)
if __name__=='__main__':
    assert hashlib.sha256(P.read_bytes()).hexdigest()==index['sha256']
    im=Image.open(P)
    im.crop((2450,180,4950,2800)).resize((1250,1310)).save(D/'wheel.jpg',quality=95)
    im.crop((3450,815,4550,2190)).save(D/'arc.png')
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
    for name in windows:
        crop(im,name,1,(-330,-404,630,395)).save(D/(name+'-context.jpg'),quality=98,subsampling=0)
        detail=crop(im,name,4,(0,0,300,200))
        frame=Image.new("RGB",(1234,834),'white')
        frame.paste(detail,(34,34))
        d=ImageDraw.Draw(frame)
        for i in range(0,301,5):
            p=34+4*i
            if i%10==0:
                d.text((p,20),str(i),font=font,anchor='mb',fill='black')
                d.text((15,p),str(i),font=font,anchor='mm',fill='black')
            m=22 if i%10==0 else 28
            d.line((p,m,p,33),fill='black')
            d.line((m+5,p,33,p),fill='black')
        frame.save(D/(name+'.png'))
    for name,(x,y,r,b,angle) in windows.items():
        im.crop((x-20,y-20,r+20,b+20)).resize(((r-x+40)*4,(b-y+40)*4),Image.Resampling.NEAREST).save(D/(name+'-native.png'))
        a,b,u,c,d,v=transform(name)
        im.transform((1500,675),Image.Transform.AFFINE,(a/5,b/5,u+b*22,c/5,d/5,v+d*22),Image.Resampling.NEAREST).save(D/(name+'-pixel.png'))

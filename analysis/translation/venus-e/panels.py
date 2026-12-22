"""Normal-colour TIFF only. Rotate each sector into a local upright view, no dewarping."""
from pathlib import Path
import math, csv, hashlib
from PIL import Image,ImageDraw,ImageFont
D=Path(__file__).resolve().parent
R=D.parents[2]
with (R/'index.csv').open() as f:
    source=next(r for r in csv.DictReader(f) if r['order']=='121')
P=R/source['file']
center=(3670,1475)
# centre direction, starting with the space just left of the top
def phi(n):
    return -9+30*(n-1)
def transform(n):
    angle=math.radians(phi(n))
    s,c=math.sin(angle),math.cos(angle)
    return c,-s,center[0]-450*c+1250*s,s,c,center[1]-450*s-1250*c
def orig(n,x,y):
    a,b,u,c,d,v=transform(n)
    return round(a*x+b*y+u),round(c*x+d*y+v)
def local(n,x,y):
    a,b,u,c,d,v=transform(n)
    return round(a*(x-u)+c*(y-v)),round(b*(x-u)+d*(y-v))
if __name__=='__main__':
    assert hashlib.sha256(P.read_bytes()).hexdigest()==source['sha256']
    src=Image.open(P)
    src.crop((2440,190,4950,2790)).resize((1255,1300)).save(D/'wheel.jpg',quality=96)
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
    for n in range(1,13):
        img=src.transform((900,1000),Image.Transform.AFFINE,transform(n),Image.Resampling.BICUBIC)
        draw=ImageDraw.Draw(img)
        for i in range(0,img.height,10):
            if i%50==0:
                draw.text((i,1),str(i),font=font,anchor='mt',fill='black')
                draw.text((1,i),str(i),font=font,anchor='lm',fill='black')
            m=21 if i%50==0 else 25
            draw.line((i,m,i,29),fill='black')
            draw.line((m+3,i,32,i),fill='black')
        img.save(D/f'{n:02d}.jpg',quality=98,subsampling=0)

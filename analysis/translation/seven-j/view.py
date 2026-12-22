from PIL import Image,ImageDraw
from pathlib import Path
import math,csv,hashlib
H=Path(__file__).parent.resolve()
ROOT=H.parents[2]
src=next(r for r in csv.DictReader(open(ROOT/'index.csv')) if r['order']=='121')
p=ROOT/src['file']
assert hashlib.sha256(p.read_bytes()).hexdigest()==src['sha256']
t=[[4030,2115,4335,2370],[3990,2051,4283,2316],[4032,1922,4127,2057],[4486,1157,4640,1463],[4358,892,4469,983]]
def upright(im,deg):
    c=math.cos(math.radians(deg))
    s=math.sin(math.radians(deg))
    return im.transform((710,820),Image.Transform.AFFINE,(c,-s,3674-355*c+1240*s,s,c,1483-355*s-1240*c),Image.Resampling.BICUBIC)
def local(x,y,deg):
    c=math.cos(math.radians(deg))
    s=math.sin(math.radians(deg))
    return round(355+c*(x-3674)+s*(y-1483)),round(1240+c*(y-1483)-s*(x-3674))
def boxnear(b,deg):
    x,y,z,w=b
    p,q=zip(*(local(i,j,deg) for i in [x,z] for j in [y,w]))
    return min(p),min(q),max(p),max(q)
def detail(im,degree,region,scale,name):
    x,y,u,v=region
    part=upright(im,degree).crop(region)
    a=part.resize((part.width*scale,part.height*scale),Image.Resampling.NEAREST)
    b=Image.new('RGB',(a.width+80,a.height+44),'white')
    d=ImageDraw.Draw(b)
    b.paste(a,(40,22))
    for k in range(x,u,10):
        xx=40+scale*(k-x)
        for yy in (0,b.height-21):
            d.text((xx-10,yy),str(k),fill='black')
            d.line((xx,yy+12,xx,yy+20),fill='black')
    for k in range(y,v,10):
        yy=22+scale*(k-y)
        for xx in (7,b.width-36):d.text((xx,yy-5),str(k),fill='black')
    b.save(H/(name+'.png'))
if __name__=='__main__':
    img=Image.open(p)
    a=img.crop((2400,220,4930,2760)).resize((1265,1270))
    d=ImageDraw.Draw(a)
    for k,b in enumerate(t):
        x,y,u,v=b
        d.rectangle(((x-2400)//2,(y-220)//2,(u-2400)//2,(v-220)//2),outline='darkgreen')
        d.text(((u-2400)//2,(v-220)//2),'ABCDE'[k],fill='darkgreen')
        print('ABCDE'[k],boxnear(b,[143,143,143,79,53][k]))
    a.save(H/'map.png')
    for deg in [143,79,53]:upright(img,deg).save(H/f'{deg}.png')
    for k,(b,dg) in enumerate(zip(t,[143,143,143,79,53])):
        x,y,u,v=b
        print('ABCDE'[k],[local(i,j,dg) for i in [x,u] for j in [y,v]])
        a=img.crop(b)
        a.resize((a.width*2,a.height*2),Image.Resampling.NEAREST).save(H/('ABCDE'[k]+'-raw.png'))
    for dg,reg,z,name in [(143,(190,260,590,465),4,'AB'),(143,(260,510,510,660),5,'C'),(79,(190,245,540,435),4,'D'),(53,(125,250,600,470),3,'E')]:
        detail(img,dg,reg,z,name)
    for dg,reg,z,name in [(143,(315,274,580,358),6,'A1'),(143,(365,348,585,450),6,'B1'),(79,(202,259,365,393),6,'D1'),(53,(292,246,453,371),8,'E1')]:
        detail(img,dg,reg,z,name)

from PIL import Image,ImageDraw
from pathlib import Path
import csv,hashlib,math
H=Path(__file__).parent.resolve()
ROOT=H.parents[2]
t={127:(1500,2040,1980,2400),132:(1250,1640,1650,2110)}
src={int(r['order']):r for r in csv.DictReader(open(ROOT/'index.csv')) if int(r['order']) in t}
records={int(r['order']):r for r in csv.DictReader(open(ROOT/'analysis/dictionary/10-review/corpus/sources.csv')) if int(r['order']) in t}
def yale(n):
    assert all(records[n][k]==v for k,v in src[n].items())
    p=ROOT/src[n]['file']
    assert hashlib.sha256(p.read_bytes()).hexdigest()==src[n]['sha256']
    return Image.open(p)
def detail(im,region,scale,name):
    x,y,u,v=region
    part=im.crop(region)
    a=part.resize((part.width*scale,part.height*scale),Image.Resampling.NEAREST)
    b=Image.new('RGB',(a.width+80,a.height+44),'white')
    d=ImageDraw.Draw(b)
    b.paste(a,(40,22))
    for j in range(x,u,10):
        xx=40+scale*(j-x)
        for yy in (0,b.height-21):
            if (j%20==0 or scale>=4):
                d.text((xx-12,yy),str(j),fill='black')
            d.line((xx,yy+12,xx,yy+20),fill='black')
    for j in range(y,v,10):
        yy=22+scale*(j-y)
        for xx in (7,b.width-36):d.text((xx,yy-5),str(j),fill='black')
    b.save(H/(name+'.png'))
if __name__=='__main__':
    for n,(x,y,u,v) in t.items():
        img=yale(n)
        a=img.resize((img.width//4,img.height//4))
        d=ImageDraw.Draw(a)
        d.rectangle((x//4,y//4,u//4,v//4),outline='darkred')
        a.save(H/f'{n}.jpg',quality=95,subsampling=0)
        detail(img,(x-350,y-280,u+350,v+280),1,f'{n}-near')
        detail(img,(x,y,u,v),3,f'{n}-window')
    with open(H/'sources.csv','w') as f:
        out=csv.DictWriter(f,fieldnames=records[127].keys())
        out.writeheader();out.writerows(records.values())
def tangent(im,center,ang,w,h,k,path):
    x,y=center
    a=math.radians(ang)
    co,si=math.cos(a),math.sin(a)
    coef=(co/k,-si/k,x-(co*w-si*h)/2,si/k,co/k,y-(si*w+co*h)/2)
    a=im.transform((w*k,h*k),Image.Transform.AFFINE,coef,Image.Resampling.NEAREST)
    b=Image.new('RGB',(a.width+70,a.height+44),'white')
    d=ImageDraw.Draw(b)
    b.paste(a,(35,22))
    for j in range(0,w,10):
        xx=35+k*j
        for yy in (0,b.height-21):
            if (j%20==0 or k>=4):
                d.text((xx-12,yy),str(j),fill='black')
            d.line((xx,yy+12,xx,yy+20),fill='black')
    for j in range(0,h,10):
        yy=22+k*j
        for xx in (7,b.width-36):d.text((xx,yy-5),str(j),fill='black')
    b.save(H/path)
targets={127:((1740,2220),-156),132:((1450,1875),-137)}
if __name__=='__main__':
    for n,(center,angle) in targets.items():
        im=yale(n)
        tangent(im,center,angle,720,360,2,f'{n}-arc.png')
        tangent(im,center,angle,300,160,5,f'{n}-centre.png')
def convert(n,i,j):
    (x,y),a=targets[n]
    co,si=math.cos(math.radians(a)),math.sin(math.radians(a))
    return (round(x+co*(i-150)-si*(j-80)),round(y+si*(i-150)+co*(j-80)))
if __name__=='__main__':
    for n,r in [(127,(1650,2170,1840,2290)),(132,(1380,1800,1540,1950))]:
        img=yale(n)
        detail(img,r,8,f'{n}-native')
        for side,offset,deviation in [('right',178,20),('left',-167,-24)]:
            center,angle=targets[n]
            tangent(img,convert(n,150+offset,100),angle+deviation,260,160,4,f'{n}-{side}.png')
if __name__=='__main__':
    for n,(center,angle) in targets.items():
        im=yale(n)
        x,y=center
        co,si=math.cos(math.radians(angle)),math.sin(math.radians(angle))
        w,h,k=206,115,8
        coef=(co/k,-si/k,x-(co*w-si*h)/2,si/k,co/k,y-(si*w+co*h)/2)
        im.transform((w*k,h*k),Image.Transform.AFFINE,coef,Image.Resampling.BICUBIC).save(H/f'{n}-smooth.png')

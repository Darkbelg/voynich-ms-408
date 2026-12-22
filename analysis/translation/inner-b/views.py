from PIL import Image,ImageDraw
from pathlib import Path
import math,csv,hashlib
H=Path(__file__).parent.resolve()
ROOT=H.parents[2]
src=next(r for r in csv.DictReader(open(ROOT/'index.csv')) if r['order']=='121')
record=next(r for r in csv.DictReader(open(ROOT/'analysis/dictionary/10-review/corpus/sources.csv')) if r['order']=='121')
assert all(record[k]==v for k,v in src.items())
p=ROOT/src['file']
assert hashlib.sha256(p.read_bytes()).hexdigest()==src['sha256']
t=[[3601,1914,3767,1990],[3386,1839,3610,1974],[3229,1680,3378,1853],[3176,1446,3254,1603]]
angles=[179,202,233,265]
def coeff(k):
    x,y,u,v=t[k]
    c=math.cos(math.radians(angles[k]))
    s=math.sin(math.radians(angles[k]))
    return c,s,(x+u)/2,(y+v)/2
def upright(im,k):
    c,s,m,n=coeff(k)
    return im.transform((760,880),Image.Transform.AFFINE,(c,-s,m-380*c+555*s,s,c,n-380*s-555*c),Image.Resampling.BICUBIC)
def local(x,y,k):
    c,s,m,n=coeff(k)
    return round(380+c*(x-m)+s*(y-n)),round(555+c*(y-n)-s*(x-m))
def yale(x,y,k):
    c,s,m,n=coeff(k)
    return round(m+c*(x-380)-s*(y-555)),round(n+c*(y-555)+s*(x-380))
def detail(im,k,region,scale,name):
    x,y,u,v=region
    part=upright(im,k).crop(region)
    a=part.resize((part.width*scale,part.height*scale),Image.Resampling.NEAREST)
    b=Image.new('RGB',(a.width+80,a.height+44),'white')
    d=ImageDraw.Draw(b)
    b.paste(a,(40,22))
    for j in range(x,u,10):
        xx=40+scale*(j-x)
        for yy in (0,b.height-21):
            d.text((xx-10,yy),str(j),fill='black')
            d.line((xx,yy+12,xx,yy+20),fill='black')
    for j in range(y,v,10):
        yy=22+scale*(j-y)
        for xx in (7,b.width-36):d.text((xx,yy-5),str(j),fill='black')
    b.save(H/(name+'.png'))
if __name__=='__main__':
    img=Image.open(p)
    a=img.crop((2400,220,4930,2760)).resize((1265,1270))
    d=ImageDraw.Draw(a)
    for k,b in enumerate(t):
        label='ABCD'[k]
        x,y,u,v=b
        d.rectangle(((x-2400)//2,(y-220)//2,(u-2400)//2,(v-220)//2),outline='darkgreen')
        d.text(((u-2400)//2+2,(v-220)//2),label,fill='darkgreen')
        upright(img,k).save(H/(label+'-sector.jpg'),quality=96,subsampling=0)
        detail(img,k,(240,480,520,640),5,label)
        r=img.crop((x-18,y-18,u+18,v+18))
        r.resize((r.width*3,r.height*3),Image.Resampling.NEAREST).save(H/(label+'-raw.png'))
    a.save(H/'map.png')
    img.crop((2920,1170,4100,2230)).save(H/'continuous.png')
    with open(H/'source.csv','w') as f:
        out=csv.DictWriter(f,fieldnames=record.keys())
        out.writeheader();out.writerow(record)
    plate=Image.new('RGB',(1410,1540),'white')
    d=ImageDraw.Draw(plate)
    for i,(k,x,y) in enumerate([(0,319,516),(0,392,522),(1,314,503),(1,383,503),(2,292,515),(2,371,536),(3,306,511),(3,376,529)]):
        a=upright(img,k).crop((x,y,x+87,y+45))
        xx=6+(i%2)*705
        yy=22+(i//2)*385
        plate.paste(a.resize((696,360),Image.Resampling.NEAREST),(xx,yy))
        d.text((xx,yy-19),f"{'ABCD'[k]}   {x} to {x+87}   {y} to {y+45}",fill='black')
    plate.save(H/'compare.png')

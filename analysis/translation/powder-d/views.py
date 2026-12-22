from PIL import Image,ImageDraw
from pathlib import Path
import math,csv,hashlib
H=Path(__file__).parent.resolve()
ROOT=H.parents[2]
t={172:(990,1210,1290,1330),178:(3385,1900,3670,2040),180:(1840,2710,2140,2850)}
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
        dscale=4 if n==172 else 5
        a=img.resize((img.width//dscale,img.height//dscale))
        d=ImageDraw.Draw(a)
        d.rectangle((x//dscale,y//dscale,u//dscale,v//dscale),outline='darkred')
        a.save(H/f'{n}.jpg',quality=95,subsampling=0)
        img.crop((0,y-185,img.width,v+180)).resize((img.width//2,(v+365-y)//2)).save(H/f'{n}-rows.png')
        detail(img,(x-470,y-150,u+470,v+150),1,f'{n}-near')
        detail(img,(x-40,y-20,u+40,v+20),4,f'{n}-window')
    with open(H/'sources.csv','w') as f:
        out=csv.DictWriter(f,fieldnames=records[172].keys())
        out.writeheader();out.writerows(records.values())
    for n,r in [(172,[(1030,1190,1240,1310),(1160,1110,1340,1310)]),(178,[(3430,1880,3620,2050),(3560,1870,3760,2030)]),(180,[(1890,2730,2080,2890),(1800,2630,2040,2740)])]:
        m=yale(n)
        for j,b in enumerate(r):
            detail(m,b,6,f'{n}-zoom{j+1}')

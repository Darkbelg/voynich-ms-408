from PIL import Image,ImageDraw
from pathlib import Path
import math,csv,hashlib
H=Path(__file__).parent.resolve()
ROOT=H.parents[2]
t={102:(1080,430,1530,585),172:(2170,810,2580,970)}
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
        img.crop((0,y-185,img.width,v+180)).resize((img.width//2,(v+365-y)//2)).save(H/f'{n}-rows.png')
        detail(img,(x-260,y-115,min(u+260,img.width),v+115),1,f'{n}-near')
        detail(img,(x-40,y-20,u+40,v+20),3,f'{n}-window')
    with open(H/'sources.csv','w') as f:
        out=csv.DictWriter(f,fieldnames=records[102].keys())
        out.writeheader();out.writerows(records.values())
    for n,regions in [(102,[(1045,440,1338,598),(1280,433,1580,590)]),(172,[(2095,755,2348,945),(2290,752,2540,956),(2150,905,2490,1035)])]:
        for j,b in enumerate(regions):
            detail(yale(n),b,5,f'{n}-part{j+1}')

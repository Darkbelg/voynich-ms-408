from PIL import Image,ImageDraw
from pathlib import Path
import csv,hashlib
H=Path(__file__).parent.resolve()
ROOT=H.parents[2]
src=next(r for r in csv.DictReader(open(ROOT/'index.csv')) if r['order']=='177')
record=next(r for r in csv.DictReader(open(ROOT/'analysis/dictionary/10-review/corpus/sources.csv')) if r['order']=='177')
assert all(record[k]==v for k,v in src.items())
p=ROOT/src['file']
assert hashlib.sha256(p.read_bytes()).hexdigest()==src['sha256']
img=Image.open(p)
def detail(region,scale,name):
    x,y,u,v=region
    part=img.crop(region)
    a=part.resize((part.width*scale,part.height*scale),Image.Resampling.NEAREST)
    b=Image.new('RGB',(a.width+80,a.height+44),'white')
    d=ImageDraw.Draw(b)
    b.paste(a,(40,22))
    for j in range(x,u,10):
        xx=40+scale*(j-x)
        for yy in (0,b.height-21):
            if (j%50==0 or scale>=4):
                d.text((xx-12,yy),str(j),fill='black')
            d.line((xx,yy+12,xx,yy+20),fill='black')
    for j in range(y,v,10):
        yy=22+scale*(j-y)
        for xx in (7,b.width-36):d.text((xx,yy-5),str(j),fill='black')
    b.save(H/(name+'.png'))
if __name__=='__main__':
    img.resize((img.width//3,img.height//3)).save(H/'page.jpg',quality=95,subsampling=0)
    img.crop((0,1000,img.width,1900)).resize((img.width//2,450)).save(H/'lines.png')
    detail((900,1100,2500,1840),1,'neighbours')
    detail((400,0,2050,700),1,'top')
    detail((1970,1380,2220,1590),5,"row-contact")
    detail((1650,1380,2060,1680),3,"row-gap")
    detail((1020,80,1330,260),4,"upper")
    for j,r in [('target',(1820,1430,2000,1580)),('after',(1990,1430,2210,1580)),('top-detail',(1040,60,1250,220)),('before',(1580,1420,1840,1580)),('earlier',(1390,1420,1620,1580))]:
        detail(r,6,f'{j}')
    with open(H/'sources.csv','w') as f:
        out=csv.DictWriter(f,fieldnames=record.keys())
        out.writeheader();out.writerow(record)

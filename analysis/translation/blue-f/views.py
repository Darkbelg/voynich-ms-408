from PIL import Image,ImageDraw
from pathlib import Path
import csv,hashlib
H=Path(__file__).parent.resolve()
ROOT=H.parents[2]
src=next(r for r in csv.DictReader(open(ROOT/'index.csv')) if r['order']=='111')
record=next(r for r in csv.DictReader(open(ROOT/'analysis/dictionary/10-review/corpus/sources.csv')) if r['order']=='111')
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
    img.crop((0,250,img.width,1980)).resize((img.width//2,865)).save(H/'lines.png')
    detail((250,420,2050,1820),1,'neighbours')
    for j,r in [(2,(1480,570,1720,720)),(8,(930,910,1150,1060)),(9,(720,990,980,1150)),(11,(790,1210,1040,1350)),(15,(780,1530,1080,1690))]:
        detail(r,5,f'detail{j}')
    with open(H/'sources.csv','w') as f:
        out=csv.DictWriter(f,fieldnames=record.keys())
        out.writeheader();out.writerow(record)
    for k,r in [(2,(1430,490,1790,790)),(8,(880,810,1190,1090)),(9,(660,880,1100,1170)),(11,(730,1080,1100,1390)),(15,(750,1460,1130,1760))]:
        detail(r,3,f'near{k}')
    detail((930,1560,1090,1700),9,'cups')
    detail((890,1180,1040,1340),8,'tail')

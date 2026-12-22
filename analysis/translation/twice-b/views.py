from PIL import Image,ImageDraw
from pathlib import Path
import csv,hashlib
H=Path(__file__).parent.resolve()
ROOT=H.parents[2]
src=next(r for r in csv.DictReader(open(ROOT/'index.csv')) if r['order']=='88')
record=next(r for r in csv.DictReader(open(ROOT/'analysis/dictionary/10-review/corpus/sources.csv')) if r['order']=='88')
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
    img.crop((0,820,img.width,1540)).resize((img.width//2,360)).save(H/'line.png')
    detail((600,920,2250,1460),1,'neighbours')
    for j,x in enumerate((850,1050,1210,1360,1530,1740,1890)):
        detail((x,1120,x+240,1300),6,f'detail{j}')
    with open(H/'sources.csv','w') as f:
        out=csv.DictWriter(f,fieldnames=record.keys())
        out.writeheader();out.writerow(record)
    for k,(a,b,c,d) in enumerate([(1060,1160,1190,1250),(1210,1170,1340,1260),(1350,1170,1490,1260),(1750,1160,1880,1250)]):
        detail((a,b,c,d),9,f'compare{k}')

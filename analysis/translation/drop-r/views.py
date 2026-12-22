from pathlib import Path
import hashlib,csv
from PIL import Image,ImageDraw
here=Path(__file__).resolve().parent
repo=here.parents[2]
src=next(r for r in csv.DictReader((repo/'index.csv').open()) if r['order']=='162')
record=next(r for r in csv.DictReader((repo/'analysis/dictionary/10-review/corpus/sources.csv').open()) if r['order']=='162')
assert all(record[k]==v for k,v in src.items())
assert hashlib.sha256((repo/src['file']).read_bytes()).hexdigest()==src['sha256']
with (here/'sources.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=record.keys());w.writeheader();w.writerow(record)
im=Image.open(repo/src['file'])
def detail(region,scale,name):
    x,y,u,v=region
    part=im.crop(region)
    a=part.resize((part.width*scale,part.height*scale),Image.Resampling.NEAREST)
    b=Image.new('RGB',(a.width+80,a.height+44),'white')
    d=ImageDraw.Draw(b)
    b.paste(a,(40,22))
    for j in range(x,u,10):
        xx=40+scale*(j-x)
        for yy in (0,b.height-21):
            if j%50==0 or scale>=4:d.text((xx-12,yy),str(j),fill='black')
            d.line((xx,yy+12,xx,yy+20),fill='black')
    for j in range(y,v,10):
        yy=22+scale*(j-y)
        if j%50==0 or scale>=3:
            for xx in (7,b.width-36):d.text((xx,yy-5),str(j),fill='black')
    b.save(here/(name+'.png'))
if __name__=='__main__':
    im.resize((im.width//5,im.height//5)).save(here/'page.jpg',quality=96,subsampling=0)
    detail((5150,2250,6900,3000),1,'setting')
    detail((5400,2420,6680,2810),1,'row')
    im.crop((5020,0,9078,3777)).resize((2029,1888)).save(here/'panel.jpg',quality=96,subsampling=0)
    im.crop((5050,1750,9050,3300)).resize((2000,775)).save(here/'band.jpg',quality=96,subsampling=0)
    detail((5480,2490,5760,2740),5,'a')
    detail((5720,2490,6090,2740),4,'b')
    detail((6020,2490,6410,2740),4,'c')
    detail((6370,2490,6730,2740),4,'d')
    detail((5550,2540,5750,2710),7,'opening')
    detail((5730,2510,5950,2710),7,'raised')
    detail((5940,2510,6170,2720),6,'bend')
    detail((6080,2520,6320,2720),6,'bowl')
    detail((6300,2520,6580,2720),5,'end')
    detail((6470,2450,7200,2820),2,'following')
    detail((6980,2350,8000,2970),1,'fold')
    detail((7100,2220,8960,2970),1,'far')
    detail((6520,2530,6750,2710),6,'three')
    detail((5980,2530,6190,2700),7,'isolated')
    detail((5760,2520,6000,2680),6,'pair')

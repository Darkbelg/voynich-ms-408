from pathlib import Path
import hashlib,csv
from PIL import Image,ImageDraw
here=Path(__file__).resolve().parent
repo=here.parents[2]
src=next(r for r in csv.DictReader((repo/'index.csv').open()) if r['order']=='160')
record=next(r for r in csv.DictReader((repo/'analysis/dictionary/10-review/corpus/sources.csv').open()) if r['order']=='160')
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
    im.resize((im.width//2,im.height//2)).save(here/'page.jpg',quality=96,subsampling=0)
    detail((900,1950,2700,3150),1,'setting')
    detail((2180,2470,2480,2640),5,'right')
    detail((1150,2550,1960,2800),2,'left')
    detail((1790,2440,2300,2790),3,'between')
    detail((2180,2320,2790,2850),2,'outer')
    detail((2230,2440,2540,2660),5,'outer-join')
    detail((1180,2540,1520,2800),5,'inner-start')
    detail((1500,2540,1800,2800),5,'inner-mid')
    detail((1760,2520,2050,2800),5,'inner-end')
    detail((1050,2200,2790,2920),1,'line')
    detail((1300,2600,1520,2800),7,'dark')
    detail((1180,2560,1340,2690),7,'short')
    detail((1690,2580,1870,2740),7,'hook')
    detail((2250,2440,2440,2620),7,'outer-start')
    detail((2450,2480,2730,2660),5,'outer-end')
    detail((2300,2600,2720,2820),4,'outer-low')
    detail((2430,2400,2740,2560),4,'outer-over')
    detail((1390,2450,1800,2670),4,'inner-over')
    detail((1080,2440,1440,2670),4,'inner-over-left')

from PIL import Image,ImageDraw
from pathlib import Path
import csv,hashlib
H=Path(__file__).parent.resolve()
ROOT=H.parents[2]
src=next(r for r in csv.DictReader(open(ROOT/'index.csv')) if r['order']=='175')
record=next(r for r in csv.DictReader(open(ROOT/'analysis/dictionary/10-review/corpus/sources.csv')) if r['order']=='175')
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
    detail((450,950,2250,1560),1,'upper')
    detail((450,1700,2250,2290),1,'lower')
    with open(H/'sources.csv','w') as f:
        out=csv.DictWriter(f,fieldnames=record.keys())
        out.writeheader();out.writerow(record)
    detail((180,1060,2590,1530),1,'upper-row')
    detail((180,1730,2590,2180),1,'lower-row')
    detail((1070,1120,1390,1440),2,'upper-match')
    detail((1210,1770,1590,2090),2,'lower-match')
    detail((2010,1710,2470,2090),2,'lower-other')
    detail((940,1080,1290,1200),4,'upper-left')
    detail((1220,1060,1550,1190),4,'upper-right')
    detail((930,1730,1350,1850),4,'lower-left')
    detail((1430,1740,1740,1890),4,'lower-right')
    detail((500,1040,1500,1220),2,'upper-first')
    detail((1500,1040,2500,1220),2,'upper-last')
    detail((500,1680,1500,1860),2,'lower-first')
    detail((1500,1680,2500,1860),2,'lower-last')
    detail((1150,1770,1360,1870),7,'lower-crossing')
    detail((1230,1110,1390,1210),7,'upper-pair')

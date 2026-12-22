from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import csv
D=Path(__file__).resolve().parent
R=D.parents[2]
with (R/'index.csv').open() as f:
    rows={int(r['order']):r for r in csv.DictReader(f)}
def crop(scan,b,filename,scale=1):
    im=Image.open(R/rows[scan]['file']).crop(b)
    if scale!=1:im=im.resize(tuple(round(x*scale) for x in im.size))
    im.save(D/filename,quality=96)
if __name__=='__main__':
    crop(122,(2500,140,4940,2900),'right122.jpg',.7)
    crop(121,(2520,210,4890,2740),'right121.jpg',.65)
    crop(121,(180,600,2450,3090),'left121.jpg',.65)
    crop(123,(4500,400,7350,3150),'right123.jpg',.6)
    crop(124,(3540,690,5580,2720),'middle124.jpg',.78)
    crop(124,(5670,620,8010,2890),'right124.jpg',.7)
    crop(125,(150,650,2360,2920),'whole125.jpg',.8)
    crop(122,(2630,360,3370,1100),'speck.jpg',1.25)
    crop(122,(2600,1480,3500,2570),'sw.jpg',1.2)
    crop(122,(4150,1320,4890,2320),'east.jpg',1.0)
    crop(125,(300,1040,750,1420),'nw125.jpg',1.8)
    crop(125,(1850,1830,2380,2280),'se125.jpg',1.5)
    crop(126,(3420,1060,4640,2330),'middle126.jpg')
    crop(126,(3740,1390,4390,2050),'inner126.jpg',2.2)
    crop(126,(3780,1480,3970,1620),'tip126.jpg',4)
    crop(124,(6730,760,7500,1570),'top124.jpg',1.3)
    crop(124,(6330,1640,7050,2230),'bottom124.jpg',1.25)
    crop(124,(6950,1460,7490,2020),'se124.jpg',1.45)
    crop(124,(6240,1280,6690,1790),'west124.jpg',1.4)

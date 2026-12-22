from pathlib import Path
import hashlib,csv
from PIL import Image,ImageDraw
here=Path(__file__).resolve().parent
repo=here.parents[2]
index={r['order']:r for r in csv.DictReader((repo/'index.csv').open())}
sources=[r for r in csv.DictReader((repo/'analysis/dictionary/10-review/corpus/sources.csv').open()) if r['order'] in ('28','178','180')]
with (here/'sources.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=sources[0].keys());w.writeheader()
    for r in sources:
        assert all(r[k]==v for k,v in index[r['order']].items())
        assert hashlib.sha256((repo/r['file']).read_bytes()).hexdigest()==r['sha256']
        w.writerow(r)
def detail(region,scale,name):
    x,y,u,v=region
    part=im.crop(region)
    a=part.resize((part.width*scale,part.height*scale),Image.Resampling.NEAREST)
    b=Image.new('RGB',(a.width+80,a.height+44),'white')
    d=ImageDraw.Draw(b)
    b.paste(a,(40,22))
    for j in range(x,u,50):
        xx=40+scale*(j-x)
        for yy in (0,b.height-21):
            d.text((xx-12,yy),str(j),fill='black')
            d.line((xx,yy+12,xx,yy+20),fill='black')
    for j in range(y,v,50):
        yy=22+scale*(j-y)
        for xx in (7,b.width-36):d.text((xx,yy-5),str(j),fill='black')
    b.save(here/(name+'.png'))
regions={'28':[], '178':[((5450,0,6900,1350),1,'178-row')], '180':[((1100,1250,2350,2700),1,'180-row')]}
regions['28'] += [((1200,1000,2500,2250),1,'28-heads'),((1250,2350,2500,3650),1,'28-base')]
regions['178'] += [((5900,100,6450,1100),2,'178-detail')]
regions['180'] += [((1750,2300,2100,2550),4,'180-gap'),((1500,2250,1900,2500),3,'180-base'),((1500,1550,1950,2250),2,'180-upper'),((1500,2200,2100,2550),2,'180-labels'),((350,2200,2900,2750),1,'180-line')]
for r in sources:
    page=r['order']
    im=Image.open(repo/r['file'])
    k=2 if page=='28' else 5
    im.resize((im.width//k,im.height//k)).save(here/(page+'.jpg'),quality=96,subsampling=0)
    for x,s,n in regions[page]:detail(x,s,n)

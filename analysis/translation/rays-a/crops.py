"""Reproduce the ordinary colour windows and orientation aids on scan 126."""
from pathlib import Path
import csv,hashlib,math
from PIL import Image
D=Path(__file__).resolve().parent
with (D.parents[2]/'index.csv').open() as f:
    source=next(r for r in csv.DictReader(f) if r['order']=='126')
path=D.parents[2]/source['file']
assert hashlib.sha256(path.read_bytes()).hexdigest()==source['sha256']
cx,cy=4067,1723
with Image.open(path) as im:
    for name,r in [('context',1450),('centre',510),('near',290)]:
        crop=im.crop((cx-r,cy-r,cx+r,cy+r))
        if name=='context':crop=crop.resize((1450,1450),Image.Resampling.LANCZOS)
        crop.save(D/(name+'.png'))
# Directions from shaft and baseline measurements, with original position as origin.
centres=[(4002,1591,63),(4162,1596,125),(4222,1774,180),(4089,1894,250),(3953,1833,322),(3892,1698,0)]
with Image.open(path) as im:
    for sector,(x,y,deg) in enumerate(centres,1):
        field=im.crop((x-166,y-166,x+166,y+166))
        field=field.rotate(deg,resample=Image.Resampling.BICUBIC)
        field.crop((52,93,280,239)).resize((912,584),Image.Resampling.NEAREST).save(D/f'sector{sector}.png')
# Diagnostic sampling only. Clockwise from north, keeping Yale RGB at nearest original pixel.
# Include a 20 degree overlap across the origin to check entries which cross the cut.
with Image.open(path) as im:
    sample=im.load()
    def annulus(name,out,limit,step):
        width=380*step; height=out-limit
        view=Image.new('RGB',(width,height)); pixels=view.load()
        for x in range(width):
            angle=math.radians(x/step)
            dx,dy=math.sin(angle),-math.cos(angle)
            for y in range(height):
                r=out-y
                pixels[x,y]=sample[round(cx+r*dx),round(cy+r*dy)]
        view.save(D/(name+'.png'))
        for i in [0,1]:
            view.crop((i*180*step,0,(i*180+200)*step,height)).save(D/f'{name}{i}.png')
    annulus('inner',335,0,8)
    annulus('blue',735,300,9)
with Image.open(D/'inner.png') as im:
    for i in range(4):
        im.crop((720*i,0,720*i+800,135)).resize((1600,270),Image.Resampling.NEAREST).save(D/f'arc{i}.png')
with Image.open(D/'near.png') as im:
    im.resize((1740,1740),Image.Resampling.NEAREST).save(D/'pixels.png')
# Native pixels shown as squares, no rotation or interpolation.
with Image.open(path) as im:
    for name,box in [('south',(4045,1780,4150,1985)),('southwest',(3880,1755,4040,1910)),('north',(3900,1480,4260,1685))]:
        field=im.crop(box)
        k=4 if name=='north' else 7
        field.resize((field.width*k,field.height*k),Image.Resampling.NEAREST).save(D/(name+'.png'))
tips=[(4112,1475),(4281,1620),(4224,1907),(3973,1966),(3818,1790),(3857,1587)]
with Image.open(path) as im:
    for i,(x,y) in enumerate(tips,1):
        field=im.crop((x-90,y-90,x+90,y+90))
        field.resize((540,540),Image.Resampling.NEAREST).save(D/f'tip{i}.png')

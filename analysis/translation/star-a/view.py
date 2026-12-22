"""Lossless crop and enlarged details with pixel coordinates outside the ink."""
from pathlib import Path
import csv,hashlib
from PIL import Image, ImageDraw, ImageFont
D=Path(__file__).resolve().parent
R=D.parents[2]
with (R/'index.csv').open() as f:
    s=next(row for row in csv.DictReader(f) if row['order']=='195')
p=R/s['file']
assert hashlib.sha256(p.read_bytes()).hexdigest()==s['sha256']
source=Image.open(p)
source.crop((120,1900,2410,2450)).save(D/'context.png')
for i,left in enumerate([350,800,1250,1700],1):
    top=2050
    width,height=550,220
    scale=3
    im=Image.new('RGB',(scale*width+46,scale*height+42),'white')
    im.paste(source.crop((left,top,left+width,top+height)).resize((scale*width,scale*height)),(45,40))
    draw=ImageDraw.Draw(im)
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
    for x in range(0,width,10):
        pos=45+x*scale
        draw.line((pos,39,pos,26 if x%50==0 else 34),'black')
        if x%50==0:draw.text((pos,22),str(x+left),'black',font=font,anchor='mb')
    for y in range(0,height,25):
        pos=40+y*scale
        draw.line((40,pos,44,pos),'black')
        draw.text((36,pos),str(y+top),'black',font=font,anchor='rm')
    im.save(D/f'{i}.png')
def stack(regions,scale,width,stroke,filename):
    img=Image.new("RGB",(1760,len(regions)*stroke),"white")
    for j,(x,y) in enumerate(regions):
        d=ImageDraw.Draw(img)
        for xx in range(0,width-10,10):
            d.text((xx*scale+(10 if scale==5 else 12),j*stroke+5),str(x+xx),font=font,fill='black')
            d.line((xx*scale+24,j*stroke+23,xx*scale+24,j*stroke+33),fill='black')
        img.paste(source.crop((x,y,x+width,y+80)).resize((width*scale,80*scale)),(24,j*stroke+34))
    img.save(D/filename)
stack([(625,2110),(932,2110),(1260,2110),(1440,2110),(1620,2110),(1870,2120)],5,330,440,"detail.png")
stack([(1730,2104),(1130,2104)],8,210,700,"limits.png")

"""From maps-b, python3 inspect_map.py 119 [x0 y0 x1 y1 [clockwise [scale [plain]]]]"""
import sys,csv
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
root=Path('../../../..')
allowed=set(range(119,127))|set(range(133,145))|set(range(151,178))|set(range(184,195))|set(range(201,214))
def boxes(n):
    with open('../../08-concordance/mapping/groups.csv') as f:
        return {r['box']:tuple(int(r[k]) for k in ('x0','y0','x1','y1')) for r in csv.DictReader(f) if int(r['scan'])==n}
def render(n,*args):
    n=int(n)
    assert n in allowed
    with open(root/'index.csv') as f:
        r=next(r for r in csv.DictReader(f) if int(r['order'])==n)
    im=Image.open(root/r['file'])
    a,b,c,d=map(int,args[:4]) if args else (0,0,*im.size)
    im=im.crop((a,b,c,d)).convert('RGB')
    t=int(args[4]) if len(args)>4 else 0
    s=float(args[5]) if len(args)>5 else (1 if args else min(1550/im.height,2100/im.width))
    plain=len(args)>6
    draw=ImageDraw.Draw(im)
    for k,(x,y,u,v) in boxes(n).items():
        if u<=a or v<=b or x>=c or y>=d:continue
        color='#df0070' if k.startswith('M') else '#0065ee'
        if not plain:draw.rectangle((x-a,y-b,u-a-1,v-b-1),outline=color,width=2 if args else 4)
        if args:
            if not plain:draw.text((x-a,y-b-11),k,fill=color,stroke_fill='white',stroke_width=1)
            print(k,x,y,u,v)
    if s!=1:im=im.resize((round(im.width*s),round(im.height*s)),Image.Resampling.LANCZOS)
    Path('views').mkdir(exist_ok=True)
    path='views/'+str(n)+('_crop' if args else '')+'.jpg'
    im.rotate(-t,expand=True).save(path,quality=91)
    print(Path(path).resolve())
if __name__=='__main__':render(*sys.argv[1:])

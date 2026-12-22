"""cmp.py OUT H spec... ; spec = scan:x0,y0,x1,y1[:m][:c]  m mirror, c contrast. Side by side at height H"""
import csv,sys
from pathlib import Path
from PIL import Image,ImageOps,ImageDraw
Image.MAX_IMAGE_PIXELS=None
R=Path('.')
F={int(r['order']):R/r['file'] for r in csv.DictReader(open(R/'index.csv'))}
out,H,*S=sys.argv[1:];H=int(H);ims=[]
for s in S:
    p=s.split(':');n=int(p[0]);im=Image.open(F[n]).convert('RGB');b=[int(v) for v in p[1].split(',')] if p[1] else [0,0,*im.size]
    im=im.crop(b)
    f=p[2] if len(p)>2 else ''
    if 'm' in f: im=ImageOps.mirror(im)
    if 'c' in f: im=ImageOps.autocontrast(im,cutoff=2)
    im=im.resize((round(im.width*H/im.height),H),Image.LANCZOS);ims.append(im)
W=sum(i.width+10 for i in ims);o=Image.new('RGB',(W,H),'magenta');x=0
for i in ims:o.paste(i,(x,0));x+=i.width+10
o.save(R/'analysis/claim-review/packets/work/a-19'/out,quality=88);print(o.size)

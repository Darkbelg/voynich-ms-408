"""b-19: side-by-side cuts. args: OUT edge spec... ; spec = scan:x0,y0,x1,y1[:m] (m = mirrored) [c = contrast]"""
import csv,sys
from pathlib import Path
from PIL import Image,ImageOps,ImageDraw
Image.MAX_IMAGE_PIXELS=None
R=Path(__file__).resolve().parents[4]
F={int(r['order']):R/r['file'] for r in csv.DictReader(open(R/'index.csv'))}
out,h,*S=sys.argv[1:];h=int(h);I=[]
for s in S:
    p=s.split(':');f=p[2] if len(p)>2 else ''
    im=Image.open(F[int(p[0])]).convert('RGB').crop(tuple(map(int,p[1].split(','))))
    if 'm' in f: im=ImageOps.mirror(im)
    if 'c' in f: im=ImageOps.autocontrast(im,cutoff=(8,2))
    I.append(im.resize((max(1,round(im.width*h/im.height)),h),Image.LANCZOS))
W=sum(i.width+12 for i in I);C=Image.new('RGB',(W,h),(255,0,255));x=0
for i in I: C.paste(i,(x,0));x+=i.width+12
C.save(Path(__file__).parent/('b-19-'+out+'.jpg'),quality=90);print(C.size)

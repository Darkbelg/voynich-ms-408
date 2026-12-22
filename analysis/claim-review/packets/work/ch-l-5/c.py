import sys,glob
from PIL import Image,ImageOps,ImageEnhance
Image.MAX_IMAGE_PIXELS=None
R='./'
# args: out h cols spec...  spec = scan:x0,y0,x1,y1[:flags]  flags m mirror c contrast s saturation
out,h,cols=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
ims=[]
for s in sys.argv[4:]:
    p=s.split(':'); f=glob.glob(f'{R}images/{int(p[0]):03d}_*')[0]
    im=Image.open(f).convert('RGB').crop(tuple(map(int,p[1].split(','))))
    fl=p[2] if len(p)>2 else ''
    if 'm' in fl: im=ImageOps.mirror(im)
    im=im.resize((max(1,im.width*h//im.height),h),Image.LANCZOS)
    if 'c' in fl: im=ImageOps.autocontrast(im,cutoff=1)
    if 's' in fl: im=ImageEnhance.Color(im).enhance(2.2)
    ims.append(im)
rows=[ims[i:i+cols] for i in range(0,len(ims),cols)]
W=max(sum(i.width+8 for i in r) for r in rows); H=len(rows)*(h+8)
o=Image.new('RGB',(W,H),(255,0,255)); y=0
for r in rows:
    x=0
    for i in r: o.paste(i,(x,y)); x+=i.width+8
    y+=h+8
o.save(R+'analysis/claim-review/packets/work/ch-l-5/'+out,quality=92); print(out,o.size)

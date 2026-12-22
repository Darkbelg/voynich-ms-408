import sys,csv
from PIL import Image, ImageDraw
from pathlib import Path
Image.MAX_IMAGE_PIXELS=None
W=Path('./analysis/claim-review/packets/work'); R=W.parents[3]
F={int(r['order']):r['file'] for r in csv.DictReader(open(R/'index.csv'))}
def f(n):
    p=R/F[n]; return p if p.exists() else R/'images'/F[n]
# args: out height  scan:x0,y0,x1,y1:rotCW ...
out=sys.argv[1];H=int(sys.argv[2]);T=[]
for a in sys.argv[3:]:
    n,b,r=(a.split(':')+['0'])[:3]; im=Image.open(f(int(n))).convert('RGB'); b=[int(v) for v in b.split(',')]
    im=im.crop((max(b[0],0),max(b[1],0),min(b[2],im.width),min(b[3],im.height))).rotate(-int(r),expand=True)
    s=H/im.height; im=im.resize((max(1,round(im.width*s)),H),Image.LANCZOS); T.append(im)
C=Image.new('RGB',(sum(t.width+15 for t in T),H),'magenta'); x=0
for t in T: C.paste(t,(x,0)); x+=t.width+15
C.save(W/f'b-18-{out}.jpg',quality=90); print(out,C.size)

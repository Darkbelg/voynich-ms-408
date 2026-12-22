import csv, sys, os
from PIL import Image, ImageDraw, ImageFont
Image.MAX_IMAGE_PIXELS=None
ROOT='.'
paths={int(r['order']):ROOT+'/'+r['file'] for r in csv.DictReader(open(ROOT+'/index.csv'))}
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',18)
def crop(scan,box,rot=0,mx=int(os.environ.get("MX","110")),my=int(os.environ.get("MY","70")),scale=float(os.environ.get("SC","2.0"))):
    x0,y0,x1,y1=box; im=Image.open(paths[scan]).convert('RGB')
    if rot:
        m=max(x1-x0,y1-y0)//2+max(mx,my); cx,cy=(x0+x1)//2,(y0+y1)//2
        c=im.crop((cx-m-60,cy-m-60,cx+m+60,cy+m+60)).rotate(rot,resample=Image.BICUBIC,expand=False,fillcolor=(255,255,255))
        W,H=c.size; w=(x1-x0) if abs(rot)%180<45 or abs(rot)%180>135 else (y1-y0); h=(y1-y0) if w==(x1-x0) else (x1-x0)
        c=c.crop((W//2-w//2-mx,H//2-h//2-my,W//2+w//2+mx,H//2+h//2+my)); mark=None
    else:
        c=im.crop((x0-mx,y0-my,x1+mx,y1+my)); mark=(mx,my,mx+x1-x0,my+y1-y0)
    c=c.resize((int(c.width*scale),int(c.height*scale)),Image.LANCZOS)
    if mark:
        d=ImageDraw.Draw(c); a=[int(v*scale) for v in mark]; d.line([a[0],a[3]+6,a[2],a[3]+6],fill=(220,60,0),width=3)
    return c
def sheet(items,out,W=1100):
    ims=[]
    for lab,scan,box,rot in items:
        c=crop(scan,box,rot); 
        if c.width>W: c=c.resize((W,int(c.height*W/c.width)),Image.LANCZOS)
        ims.append((lab,c))
    H=sum(c.height+30 for _,c in ims)+10; S=Image.new('RGB',(W+20,H),(240,240,235)); d=ImageDraw.Draw(S); y=5
    for lab,c in ims:
        d.text((10,y),lab,fill=(0,0,0),font=font); y+=26; S.paste(c,(10,y)); y+=c.height+4
    S.save(out); print(out,S.size)
if __name__=='__main__':
    import json
    items=json.load(open(sys.argv[1])); sheet([(i[0],i[1],tuple(i[2]),i[3]) for i in items],sys.argv[2])

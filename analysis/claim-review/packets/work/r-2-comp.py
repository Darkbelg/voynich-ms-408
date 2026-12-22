import sys; sys.argv=['x']
import csv
from PIL import Image,ImageDraw
Image.MAX_IMAGE_PIXELS=None
R='./'
rows={r['id']:r for r in csv.DictReader(open(R+'analysis/herbal-index/voynich.tsv'),delimiter='\t')}
def c(i,f=None):
    r=rows[i]; im=Image.open(R+r['image']).convert('RGB'); b=[int(float(v)) for v in r['box'].split(',')]
    if f: w,h=b[2]-b[0],b[3]-b[1]; b=[int(b[0]+f[0]*w),int(b[1]+f[1]*h),int(b[0]+f[2]*w),int(b[1]+f[3]*h)]
    return im.crop(b),r,b
def comp(name,items,cols=3,s=620):
    S=Image.new('RGB',(cols*s,-(-len(items)//cols)*s),'white');d=ImageDraw.Draw(S)
    for k,it in enumerate(items):
        i,f=it if isinstance(it,tuple) else (it,None); im,r,b=c(i,f); q=min((s-8)/im.width,(s-22)/im.height); im=im.resize((int(im.width*q),int(im.height*q)),Image.LANCZOS)
        x,y=k%cols*s,k//cols*s; S.paste(im,(x,y+18)); d.text((x+2,y+3),f"{i} {r['folio']} s{r['scan']} {b}",fill='red'); print(name,i,r['folio'],r['scan'],b)
    S.save(f'{R}analysis/claim-review/packets/work/r-2-{name}.jpg',quality=88)
root=(0.1,.68,1,1)
def cc(name,items,cols=2,s=950):
    S=Image.new('RGB',(cols*s,-(-len(items)//cols)*s),'white');d=ImageDraw.Draw(S)
    idx={int(r['order']):r['file'] for r in csv.DictReader(open(R+'index.csv'))}
    for k,(sc,b) in enumerate(items):
        f=idx[sc] if isinstance(sc,int) else None
        im=Image.open(R+(f if f.startswith('images') else 'images/'+f)).convert('RGB').crop(b) if f else Image.open(sc).convert('RGB')
        q=min((s-8)/im.width,(s-22)/im.height);im=im.resize((int(im.width*q),int(im.height*q)),Image.LANCZOS);x,y=k%cols*s,k//cols*s;S.paste(im,(x,y+18));d.text((x+2,y+3),f'{sc} {b}',fill='red')
    S.save(f'{R}analysis/claim-review/packets/work/r-2-{name}.jpg',quality=90)
P=R+'analysis/claim-review/packets/pairs/ms/'
cc('z1',[(180,(2900,2300,3950,2900)),(74,(1420,1850,2700,2550)),(180,(2900,2850,3985,3538)),(74,(1250,2550,2550,3700))])
cc('z2',[(154,(1520,1420,2350,2050)),(141,(1130,2550,2000,3350)),(154,(1650,350,2450,1000)),(141,(1180,1080,2080,1850))])
cc('z3',[(166,(1380,1050,2350,1800)),(177,(948,96,1537,480)),(P+'80-288-2035-1383-3656.jpg',0),(P+'80-1124-113-2796-3694.jpg',0)])
cc('z4',[(180,(5270,2700,6827,3397)),(36,(850,2900,2550,3743))],1,1500)

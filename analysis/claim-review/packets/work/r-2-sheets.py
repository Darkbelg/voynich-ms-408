import csv
from PIL import Image,ImageDraw
Image.MAX_IMAGE_PIXELS=None
R='./'
rows=list(csv.DictReader(open(R+'analysis/herbal-index/voynich.tsv'),delimiter='\t'))
cache=[None,None]
def crop(r):
    if cache[0]!=r['image']: cache[:]=[r['image'],Image.open(R+r['image']).convert('RGB')]
    return cache[1].crop([int(float(v)) for v in r['box'].split(',')])
def sheets(sel,cols,w,h,n,name):
    for k in range(0,len(sel),n):
        g=sel[k:k+n]; S=Image.new('RGB',(cols*w,-(-len(g)//cols)*h),'white'); d=ImageDraw.Draw(S)
        for i,r in enumerate(g):
            c=crop(r); c.thumbnail((w-6,h-18)); x,y=i%cols*w,i//cols*h; S.paste(c,(x,y+16)); d.text((x+2,y+2),r['id']+' '+r['folio']+' s'+r['scan'],fill='red')
        S.save(f'{R}analysis/claim-review/packets/work/r-2-{name}{k//n:02d}.jpg',quality=85); print(name,k//n,g[0]['id'],g[-1]['id'])
sheets([r for r in rows if r['id'][0]=='H'],7,280,380,28,'SH')
sheets([r for r in rows if r['id'][0]=='F'],8,245,245,48,'SF')

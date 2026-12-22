import sys; sys.path.insert(0,'./analysis/claim-review/tools')
from look import *
from PIL import ImageDraw
W=WORK/'r1ch'; c={}
def cut(s,b,m):
    if s not in c: c.clear(); c[s]=Image.open(scan_file(s)).convert('RGB')
    im=c[s].crop(b); im=fit(im,max(m)) ; im.thumbnail(m); return im
def sheet(items,name,nc,m):
    nr=-(-len(items)//nc); s=Image.new('RGB',(nc*m[0],nr*(m[1]+14)),'white'); d=ImageDraw.Draw(s)
    for i,(l,sc,b) in enumerate(items):
        x,y=i%nc*m[0],i//nc*(m[1]+14); s.paste(cut(sc,b,(m[0]-6,m[1])),(x,y+14)); d.text((x+2,y),l,fill='red')
    s.save(W/name,quality=86)
if __name__=='__main__':
    rows=[r for r in csv.DictReader(open(ROOT/'analysis/herbal-index/voynich.tsv'),delimiter='\t') if r['id'][0]=='F']
    it=[(f"{r['id']} {r['folio']} s{r['scan']}",int(r['scan']),[int(float(v)) for v in r['box'].split(',')]) for r in rows]
    print(len(it))
    for k in range(0,len(it),48): sheet(it[k:k+48],f'fsheet{k//48}.jpg',8,(245,300))
    sheet([('F203 collar',180,[3380,2440,3640,2620]),('f37v collar',74,[1920,2460,2180,2620]),
     ('F205 left teeth',180,[5850,400,6000,540]),('F205 right teeth',180,[6170,480,6320,620]),
     ('f47v left teeth',94,[1540,2960,1690,3110]),('f47v right teeth',94,[1950,2940,2150,3110]),
     ('F206 star',180,[7780,460,8000,720]),('f32v star',64,[1680,2580,2000,2880]),('F205/206 petiole',180,[6050,230,6500,560])],'teeth.jpg',3,(600,480))

import sys; sys.path.insert(0,'./analysis/claim-review/tools')
from look import *
from PIL import ImageDraw
rows=[r for r in csv.DictReader(open(ROOT/'analysis/herbal-index/voynich.tsv'),delimiter='\t') if r['id'][0]=='H']
W=WORK/'r1ch'
th=[]
for r in rows:
    im=Image.open(scan_file(r['scan'])); b=[int(float(v)) for v in r['box'].split(',')]
    im=im.convert('RGB').crop(b); im.thumbnail((400,520)); th.append((r,im))
n=20
for k in range(0,len(th),n):
    s=Image.new('RGB',(2000,2120),'white'); d=ImageDraw.Draw(s)
    for i,(r,im) in enumerate(th[k:k+n]):
        x,y=i%5*400,i//5*530; s.paste(im,(x,y)); d.rectangle([x,y,x+110,y+12],fill='yellow'); d.text((x+2,y),f"{r['id']} {r['folio']} s{r['scan']}",fill='black')
    s.save(W/f'sheet{k//n}.jpg',quality=85)
print(len(rows))

"""Generate details from ordinary Yale scans and image of LJS 236."""
import csv, subprocess
from pathlib import Path
D=Path(__file__).resolve().parent
A=D.parents[1]
def rows(n):
    with open(D/n) as f:return list(csv.DictReader(f,delimiter='\t'))
def crop(src,name,x,y,w,h):
    subprocess.run(['vips','crop',str(src),str(D/(str(name)+'.png')),*map(str,(x,y,w,h))],check=True)
for e in rows('hits.tsv'):
    if e['pattern'] not in ('ABCD','BCD','BDC','BCC','BDD','XY','YX') and not (e['pattern']=='BD' and e['first']=='140003008'):continue
    if e['pattern']=='BCD' and e['first'] in ('85012012','136052019','153010021'):continue
    if e['first']=='186019010':continue
    x,y,r,b=map(int,e['box'].split(','))
    x=max(0,x-290);y-=160
    crop(D/e['local'],e['first'],x,y,r-x+(530 if e['first'] in ('186019002','140003008') else 290),b-y+175)
crop(A/'manuscript-shelf/pages/ljs236/p-085.jpg','LJS-86',790,470,820,765)
crop(A.parent/'images/194_108v_1006265.tif','194040008',120,2280,2420,565)

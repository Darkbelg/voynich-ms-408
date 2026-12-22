"""Reproduce the crops and coordinate register from existing offline originals."""
from search import *
from PIL import Image
root=D.parents[2]
def crop(path,box,scale,name):
    with Image.open(path) as im:
        im=im.crop(box)
        if scale!=1:im=im.resize((im.width*scale,im.height*scale))
        im.save(D/(name+'.jpg'),quality=97)
def build():
    shelf=root/'analysis'/'manuscript-shelf'
    views={(r['id'],int(r['view'])):r for r in c.read(shelf/'views.tsv')}
    for view,box in zip((95,96,169,170),[(161,677,915,847),(830,735,1570,1050),(49,733,920,883),(420,255,1245,572)]):
        path=shelf/views['ljs236' if view<100 else 'cpp_10a_131',view]['image']
        with Image.open(path) as im:
            im.thumbnail((1200,1450))
            im.save(D/f'{view}.jpg',quality=94)
        crop(path,box,2,f'p{view}')
    scans={int(r['order']):root/r['file'] for r in c.read(root/'index.csv',',')}
    for i,box in [(9,(250,380,2350,1000)),(20,(240,310,2640,1010)),(89,(180,347,2220,1390)),(91,(160,291,2420,1210))]:
        crop(scans[i],box,1,f'f{i}')
    for label,i,b in [('9A',9,(1120,525,1980,760)),('9B',9,(789,627,1510,781)),('20A',20,(1710,537,2440,787)),('20B',20,(836,640,1805,797)),('20C',20,(866,639,1840,795)),('89A',89,(400,501,1290,696)),('89B',89,(512,1070,1410,1340)),('91A',91,(391,665,1570,923))]:
        crop(scans[i],b,2,'f'+label)
    rows=c.load(True)
    blocks,inv=stream(sorted(rows,key=lambda r:r.s in c.HOLD))
    key=25,193,163,68
    out=[]
    for s,w,loc in blocks:
        if s not in (9,20,89,91):continue
        for j,k in enumerate(w):
            r,i,e=loc[j]
            if s in (9,20) and not (22<=j<=32 if s==9 else 19<=j<=31):continue
            if s in (89,91) and r.n>12:continue
            out.append(dict(position=j,role='FNAV'[key.index(k)] if k in key else '',**r.at(i,e)))
    c.table(D/'coordinates.tsv',out)
if __name__=='__main__':build()

"""One sky and one plant example per form absent elsewhere, firm examples first."""
from photos import *
import csv,math
from collections import defaultdict
groups=defaultdict(list)
for z in csv.DictReader(open(base/'locations.tsv'),delimiter='\t'):
    if int(z['id'])<=83:groups[int(z['id'])].append(z)
def quality(z):
    return ('possible' in z['before']+z['after'],z['site'] not in ['star','figure'],z['before']!='clear')
images=[]
with tempfile.TemporaryDirectory(dir=base) as tmp,open(base/'pairs.tsv','w') as log:
    print('sheet','row','column','id','signs','sky_run','plant_run',sep='\t',file=log)
    for k,g in groups.items():
        one=sorted((z for z in g if z['section'] in ['sky','zodiac']),key=quality)[0]
        two=sorted((z for z in g if z['section']=='plant'),key=quality)[0]
        print((k-1)//20+1,(k-1)%10+1,1+((k-1)//10)%2,k,g[0]['signs'],one['run'],two['run'],sep='\t',file=log)
        for z in [one,two]:
            x,y,a,b=map(int,z['box'].split()); angle=int(z['ccw']);n=int(z['scan'])
            name=Path(tmp)/str(len(images))
            crop(name,n,(x+a)//2,(y+b)//2,angle,326,128)
            images.append(str(name)+'.jpg')
    for j in range(0,len(images),40):
        page=images[j:j+40]
        slots=[name for i in range(0,20,2) for name in page[i:i+2]+page[i+20:i+22]]
        v('arrayjoin',' '.join(slots),base/f'pairs-{1+j//40}.jpg[Q=91]','--across',4 if len(page)>20 else 2,'--shim',6)

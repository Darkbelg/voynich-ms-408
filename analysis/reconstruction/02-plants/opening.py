"""Check the two visible levels separately. Offsets point from 99 to 101."""
import csv
import numpy as np
from PIL import Image
idx={int(r['order']):r for r in csv.DictReader(open('sources.csv'))}
def page(n):
    return Image.open('../../../'+idx[n]['file']).convert('L')
a,b=page(99),page(101)
def score(box,dx,dy):
    x,y,X,Y=box
    p=np.asarray(a.crop(box),float)
    q=np.asarray(b.crop((x+dx,y+dy,X+dx,Y+dy)),float)
    p-=p.mean()
    q-=q.mean()
    return (p*q).sum()/np.sqrt((p*p).sum()*(q*q).sum())
upper=(1051,1450,1108,1488)
lower=(1061,1518,1098,1549)
for box in [upper,lower]:
    best,dx,dy=max((score(box,i,j),i,j) for i in range(-75,-19) for j in range(-15,31))
    print('fit',box,dx,dy,round(best,3))
    for other in [upper,lower]:
        print(other,'same offset, 80 above, 80 below',*[round(score(other,dx,dy+k),3) for k in (0,-80,80)])

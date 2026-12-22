"""A shape index to find contrasts and failure cases, not character classification."""
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
import csv,sys
import cv2 as cv
base=Path(__file__).resolve().parent
cache=Path(sys.argv[1])
cv.setRNGSeed(193)
cv.setNumThreads(3)
def features(data):
    valid=data['weak'][:,6]>=0
    boxes=data['weak'][valid]
    shape=np.log(boxes[:,3:5]/28)*1.6
    return np.column_stack((data['vec']/255.,shape)).astype('float32')
N=96
ids=range(1,214)
train=[]
for n in ids:
    with np.load(cache/f'{n}.npz') as data:
        train.append(features(data)[::8])
_,_,means=cv.kmeans(np.concatenate(train),N,None,(cv.TERM_CRITERIA_MAX_ITER,25,0),1,cv.KMEANS_PP_CENTERS)
nearest=[[] for i in range(N)]
scans=list(csv.DictReader(open(base.parent/'index.csv')))
stats=[]
for n in ids:
    with np.load(cache/f'{n}.npz') as data:
        rows=data['weak']; cores=data['strict']
        groups=features(data)
        D,K=cv.batchDistance(groups,means,cv.CV_32F,normType=cv.NORM_L2,K=2)
    sub=np.bincount(cores[:,6],minlength=int(rows[-1,0])+1)
    perpage={}
    with open(base/f'traces/{n:03}.csv','w') as f:
        out=csv.writer(f)
        out.writerow(['contrast','component','x','y','width','height','area','parent32','pieces54','shape','second_shape','distance','second_distance'])
        for j,x,y,w,h,area,i in rows:
            extra=[]
            if i>=0:
                k,k2=K[i]
                d,d2=D[i]
                extra=[k+1,k2,round(float(d),3),round(float(d2),3)]
                extra[1]+=1
                if k not in perpage or d<perpage[k][0]:
                    perpage[k]=(d,n,j,x,y,w,h)
            out.writerow([32,j,x,y,w,h,area,j,sub[j]]+(extra or ['']*4))
        for line in cores:
            out.writerow([54,*line,'','','','',''])
    for k,item in perpage.items(): nearest[k].append(item)
    counts=np.bincount(sub[rows[:,0]])
    stats.append([n,len(rows),len(cores),len(groups),counts[0],counts[1],sum(counts[2:])])
with open(base/'detection.csv','w') as f:
    out=csv.writer(f)
    out.writerow(['scan','contrast32','contrast54','shape_indexed','no_core','one_core','split'])
    out.writerows(stats)
# Three nearest silhouettes from distinct scans, with ink on either side.
todo={}
with open(base/'shape_examples.csv','w') as f:
    out=csv.writer(f)
    out.writerow(['shape','rank','scan','component32','x','y','width','height','distance'])
    for k,items in enumerate(nearest):
        for r,(d,n,j,x,y,w,h) in enumerate(sorted(items)[:3]):
            out.writerow([k+1,r+1,n,j,x,y,w,h,round(float(d),3)])
            todo.setdefault(n,[]).append((k,r,int(x+w//2),int(y+h//2)))
for n,items in todo.items():
    with Image.open(base.parent/scans[n-1]['file']) as im:
        for k,r,x,y in items:
            im.crop((x-100,y-85,x+100,y+85)).save(base/f'examples/b{k+1:02}-{r+1}.png')
for i in range(4):
    plate=Image.new('RGB',(1410,1400),'white')
    d=ImageDraw.Draw(plate)
    for j in range(24):
        k=24*i+j+1
        a=j%3*470;b=j//3*175
        d.text((a+2,b+60),str(k),fill='black')
        for r in range(3):
            with Image.open(base/f'examples/b{k:02}-{r+1}.png') as im:
                plate.paste(im.crop((27,3,173,167)),(a+25+147*r,b))
    plate.save(base/f'shapes-{i+1}.jpg',quality=94)
print('scan totals',np.asarray(stats).sum(axis=0))

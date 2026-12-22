"""Generate parallel observations of dark regions, without reading any transcription."""
import csv, sys
from pathlib import Path
import cv2 as cv
import numpy as np
from PIL import Image

base = Path(__file__).resolve().parent
cache = Path(sys.argv[1])
cache.mkdir(exist_ok=True)
cv.setNumThreads(1)
for row in csv.DictReader(open(base.parent/'index.csv')):
    n=int(row['order'])
    if len(sys.argv)>2 and n not in map(int,sys.argv[2:]): continue
    with Image.open(base.parent/row['file']) as im:
        w,h=im.size
        assert (w,h)==(int(row['width']),int(row['height']))
        im.resize((w//3,h//3)).save(base/f'views/{n:03}.jpg',quality=86)
        g=np.asarray(im)[:,:,1].copy()
    contrast=cv.boxFilter(g,-1,(55,55)).astype(np.int16)-g
    del g
    # The stricter mask is a subset of the more inclusive one.
    _,broad,s,_=cv.connectedComponentsWithStats((contrast>=32).astype('uint8'),connectivity=8)
    _,fine,t,_=cv.connectedComponentsWithStats((contrast>=54).astype('uint8'),connectivity=8)
    del contrast
    rows=[]; vec=[]; strong=[]
    for j in np.flatnonzero(t[:,4]>=12):
        if not j: continue
        x,y,a,b,area=map(int,t[j])
        # Label of the containing island at the first ink pixel on the top row.
        parent=broad[y,x+np.flatnonzero(fine[y,x:x+a]==j)[0]]
        strong.append([j,x,y,a,b,area,parent])
    del fine
    for j in np.flatnonzero(s[:,4]>=12):
        if not j: continue
        x,y,a,b,area=map(int,s[j])
        if area>=45 and 6<=a<=165 and 8<=b<=155 and 0.06<area/(a*b)<0.92:
            crop=(broad[y:y+b,x:x+a]==j).astype('uint8')*255
            vec.append(cv.resize(crop,(12,12),interpolation=cv.INTER_AREA).ravel())
            rows.append([j,x,y,a,b,area,len(vec)-1])
        else:
            rows.append([j,x,y,a,b,area,-1])
    del broad
    np.savez_compressed(cache/f'{n}.npz', weak=np.asarray(rows), strict=np.asarray(strong),vec=np.asarray(vec))
    print(n,len(rows),len(strong),len(vec),flush=True)

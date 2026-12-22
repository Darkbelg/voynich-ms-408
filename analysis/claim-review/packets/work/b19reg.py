"""b-19: register the six f31v patches on the mirrored f32r flower (scan 62 against 63), with controls."""
import csv,sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageOps
from scipy.ndimage import gaussian_filter
Image.MAX_IMAGE_PIXELS=None
R=Path(__file__).resolve().parents[4];F={int(r['order']):R/r['file'] for r in csv.DictReader(open(R/'index.csv'))}
def dark(i,mir):
    im=Image.open(F[i]).convert('RGB')
    if mir: im=ImageOps.mirror(im)
    a=np.asarray(im).astype('f').mean(2);b=gaussian_filter(a,30);return gaussian_filter(np.clip(b-a,0,None),5),im.width
def go(src,box,tgt,mir):
    s,_=dark(src,False);t,w=dark(tgt,mir);x0,y0,x1,y1=box;p=s[y0:y1,x0:x1];p=p-p.mean();best=[]
    for y in range(max(0,y0-150),y0+151,3):
        for x in range(0,w-(x1-x0),3):
            q=t[y:y+y1-y0,x:x+x1-x0]
            if q.shape!=p.shape: continue
            q=q-q.mean();best.append((float((p*q).sum()/np.sqrt((p*p).sum()*(q*q).sum()+1e-9)),x,y))
    best.sort(reverse=True);b=best[0];r=[k for k in best if abs(k[1]-b[1])>60 or abs(k[2]-b[2])>60][0];print(src,'->',tgt,'mirrored' if mir else 'direct','best r=%.2f x=%d y=%d'%b,'next place r=%.2f'%r[0])
go(62,(1300,195,1540,385),63,True)
for t,m in ((61,True),(63,False),(65,True),(59,True),(67,True)): go(62,(1300,195,1540,385),t,m)

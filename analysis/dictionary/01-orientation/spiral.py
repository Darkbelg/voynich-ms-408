"""One continuous alternative through the turning band on the large foldout."""
import numpy as np
from PIL import Image
from pathlib import Path
import csv

def make(out,src):
    # Local guide points in a native detail whose upper left is (6070,875).
    anchors=np.array([(988,604),(957,667),(908,734),(852,778),(773,823),(678,841),
       (594,841),(531,816),(467,779),(405,704),(361,630),(344,536),(352,449),
       (391,392),(467,344),(547,320),(630,337),(695,378),(728,433),(733,502),
       (700,577),(636,628),(554,658),(483,637),(442,590),(423,517),(433,443),
       (483,405),(543,390),(603,401),(641,431),(653,476),(655,531)],float)+[6070,875]
    # Cubic interpolant, then approximately one source pixel per column.
    padded=np.vstack([2*anchors[0]-anchors[1],anchors,2*anchors[-1]-anchors[-2]])
    t=np.arange(128)[:,None]/128
    curve=np.vstack([.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3)
        for a,b,c,d in zip(padded,padded[1:],padded[2:],padded[3:])])
    distance=np.r_[0,np.cumsum(np.linalg.norm(np.diff(curve,axis=0),axis=1))]
    x,y=[np.interp(np.arange(.5,distance[-1]),distance,col) for col in curve.T]
    dx,dy=np.gradient(x),np.gradient(y)
    norm=np.hypot(dx,dy)
    vx,vy=-dy/norm,dx/norm
    with (out/'spiral.csv').open('w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['column','x','y','vx','vy'])
        writer.writerows(zip(range(len(x)),x,y,vx,vy))
    delta=np.arange(176)[:,None]+.5-88
    # Native samples, no inter-stroke interpolation.
    with Image.open(src) as im:
        pix=np.asarray(im)
        strip=pix[np.floor(y+delta*vy).astype(int),np.floor(x+delta*vx).astype(int)]
        Image.fromarray(strip).save(out/'spiral.png')

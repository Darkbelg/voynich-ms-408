"""Run from project root. Compare the exposed strip on the four original Yale scans."""
from pathlib import Path
import csv
from PIL import Image,ImageFilter
import numpy as np
dest=Path(__file__).parent
records={int(r['order']):r for r in csv.DictReader(open('index.csv'))}
def load(n):
    im=Image.open(records[n]['file']).convert('L')
    return np.asarray(im,dtype=float)-np.asarray(im.filter(ImageFilter.BoxBlur(5)),dtype=float)
# Zero mean normalized correlation over all valid offsets.
def score(b,t):
    h,w=t.shape
    def sums(arr):
        s=np.pad(arr.cumsum(axis=0).cumsum(axis=1),((1,0),(1,0)))
        return s[h:,w:]+s[:-h,:-w]-s[:-h,w:]-s[h:,:-w]
    z=t-t.mean()
    c=np.fft.irfft2(np.fft.rfft2(b)*np.conj(np.fft.rfft2(z,b.shape)),s=b.shape)
    return c[:b.shape[0]-h+1,:b.shape[1]-w+1]/np.sqrt((z*z).sum()*np.maximum(1e-12,sums(b*b)-sums(b)**2/t.size))
def measure(b,x,y,xx,yy,w,h,dx,dy):
    t=a[y-h:y+h,x-w:x+w]
    s=score(b[yy-h-dy:yy+h+dy,xx-w-dx:xx+w+dx],t)
    j,i=np.unravel_index(s.argmax(),s.shape)
    p=s[j,i]
    s[max(0,j-10):j+11,max(0,i-10):i+11]=-np.inf
    return xx+i-dx,yy+j-dy,round(p,3),round(s.max(),3)
a=load(157)
points=[(2425,y) for y in range(300,3600,100)]+[(2470,1280),(2386,1137),(2360,2552),(2400,551),(2395,3258),(2426,1845),(2460,2910),(2457,1277),(2441,1292),(2525,1280),(2425,3600),(2419,357),(2420,508),(2420,701),(2433,3023)]
with (dest/'matches.csv').open('w') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow(['scan','x157','y157','x','y','r','best_other'])
    for n,off,ys in [(170,1956,0),(168,2161,-43),(172,2185,-60)]:
        b=load(n)
        for x,y in points:
            xx=x-off
            yy=round(ys+y*.986)
            out.writerow([n,x,y,*measure(b,x,y,xx,yy,24,32,55,78)])

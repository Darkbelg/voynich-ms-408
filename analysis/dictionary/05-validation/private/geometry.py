"""01 interchange geometry. Pixel centres at half-integers in either system."""
import math
import numpy as np
from PIL import Image

def to_source(row,u,v):
    w,h,t = int(row['width']),int(row['height']),float(row['ccw'] or 0)
    if row['kind']=='ring':
        o=int(row['overlap'])
        if t==180: u,v=w-u,h-v
        q=math.tau*(u-o)/(w-2*o)
        d=int(row['radius'])+h/2-v
        return int(row['cx'])+d*np.sin(q),int(row['cy'])-d*np.cos(q)
    x,y,a,b=(int(row[k]) for k in ('x0','y0','x1','y1'))
    c,s=math.cos(math.radians(t)),math.sin(math.radians(t))
    return (x+a)/2+(u-w/2)*c-(v-h/2)*s,(y+b)/2+(u-w/2)*s+(v-h/2)*c

def to_view(row,x,y):
    """For rings returns the central revolution. Check domain before use."""
    w,h,t = int(row['width']),int(row['height']),float(row['ccw'] or 0)
    if row['kind']=='ring':
        o=int(row['overlap'])
        dx,dy=x-int(row['cx']),y-int(row['cy'])
        u=o+(math.atan2(dx,-dy)%math.tau)*(w-2*o)/math.tau
        v=int(row['radius'])+h/2-math.hypot(dx,dy)
        return (w-u,h-v) if t==180 else (u,v)
    dx=x-(int(row['x0'])+int(row['x1']))/2
    dy=y-(int(row['y0'])+int(row['y1']))/2
    c,s=math.cos(math.radians(t)),math.sin(math.radians(t))
    return w/2+dx*c+dy*s,h/2-dx*s+dy*c

def strip(im,row):
    """Bilinear sample at the exact pixel centres defined by the mapping."""
    w,h=int(row['width']),int(row['height'])
    u=np.arange(w)+.5
    source=np.asarray(im)
    out=Image.new('RGB',(w,h))
    for j in range(0,h,32):
        v=np.arange(j,min(h,j+32))[:,None]+.5
        x,y=to_source(row,u,v)
        x,y=x-.5,y-.5
        ix,iy=np.floor(x).astype(int),np.floor(y).astype(int)
        assert ix.min()>=0 and iy.min()>=0 and ix.max()+1<im.width and iy.max()+1<im.height
        p,q=(x-ix)[:,:,None],(y-iy)[:,:,None]
        values=(1-q)*((1-p)*source[iy,ix]+p*source[iy,ix+1])+q*((1-p)*source[iy+1,ix]+p*source[iy+1,ix+1])
        out.paste(Image.fromarray(np.rint(values).astype('uint8')),(0,j))
    return out

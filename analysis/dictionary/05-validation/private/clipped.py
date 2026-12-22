"""Partial arcs only. White outside the observed source patch. No missing ink inferred."""
from layout import *
from geometry import np
def xy(a,u,v):
    q=np.deg2rad(a['start']+u*(a['end']-a['start'])/a['width'])
    d=a['outer']-v
    return a['cx']+d*np.sin(q),a['cy']-d*np.cos(q)
def uv(a,x,y):
    dx=x-a['cx']
    dy=y-a['cy']
    q=math.degrees(math.atan2(dx,-dy))%360
    return (q-a['start'])*a['width']/(a['end']-a['start']),a['outer']-math.hypot(dx,dy)
def render():
    arcs=[]
    for n,key,cx,cy,start,end,outer,inner,box in [
            (133,'c2:5',-1410,1660,71,115,1620,1400,(0,1216,76,2255)),
            (134,'c2:42',1880,1650,252,290,1610,1420,(360,1180,453,2055))]:
        a=dict(scan=n,image_id=sources[n]['image_id'],basis=key,cx=cx,cy=cy,start=start,end=end,outer=outer,
               width=round(math.radians(end-start)*(outer+inner)/2),height=outer-inner,view=f'private/arc{n}.png')
        a.update(zip(('x0','y0','x1','y1'),box))
        im=Image.open(team/'../../../'/sources[n]['file'])
        x,y=xy(a,np.arange(a['width'])+.5,np.arange(a['height'])[:,None]+.5)
        i,j=np.floor(x).astype(int),np.floor(y).astype(int)
        keep=(i>=box[0])&(i<box[2])&(j>=box[1])&(j<box[3])
        out=np.full((*x.shape,3),255,dtype='uint8')
        out[keep]=np.asarray(im)[j[keep],i[keep]]
        Image.fromarray(out).save(team/a['view'])
        arcs.append(a)
    save('arcs.csv',','.join(arcs[0]),arcs)
if __name__=='__main__':render()

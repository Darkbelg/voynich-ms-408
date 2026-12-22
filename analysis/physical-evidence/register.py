from cards import *
import sys
local_deps=Path(__file__).resolve().parent/'.deps'
if local_deps.is_dir():
    sys.path.append(str(local_deps))
import cv2 as cv
cv.setNumThreads(3)
def band(f,c):return next(r for r in manifest if r['folio']==f and r['group']=='raw' and int(r['capture'])==c)
def raw(r):
    assert ready(r)
    return np.asarray(Image.open(path(r)))
def stretch(a):
    low,high=np.percentile(a[::3,::3],[.35,99.65])
    return np.clip((a.astype('f')-low)*225/(high-low)+15,0,255).astype('uint8')
def relief(a):
    a=a.astype('f')
    b=cv.GaussianBlur(a,(0,0),4)
    d=(a-b)/np.maximum(b,np.percentile(b,75)*.25)
    return np.clip(d*510+147,0,255).astype('uint8')
def sift(a,n):
    k,d=cv.SIFT_create(n,contrastThreshold=.033).detectAndCompute(relief(a),None)
    return np.float32([p.pt for p in k]),d
def match(a,b,ratio=.76):
    (x,dx),(y,dy)=a,b
    m=cv.FlannBasedMatcher().knnMatch(dx,dy,2)
    good=[i for i,j in m if i.distance<ratio*j.distance]
    return x[[i.queryIdx for i in good]],y[[i.trainIdx for i in good]]
def apply(m,x):return cv.perspectiveTransform(np.float32(x).reshape(1,-1,2),m)[0]
def warp(a,m,scale=2):
    return cv.warpPerspective(a,m@np.diag([1/scale,1/scale,1]),(scale*W,scale*H),flags=cv.WARP_INVERSE_MAP|cv.INTER_LINEAR)
def register():
    out=[];prev=None
    for r in windows:
        l,f=r['id'],r['folio']
        cv.setRNGSeed(8021)
        if f!=prev:
            src=band(f,1)
            a=raw(src)
            sf=.375
            b=cv.resize(a,None,fx=sf,fy=sf,interpolation=cv.INTER_AREA)
            desc=sift(b,35000)
            prev=f
        y=np.asarray(Image.open('Y/'+l+'.png').convert('L'))
        u,v=match(sift(y,4000),desc)
        v=(v+.5)/sf-.5
        fit=np.arange(len(u))%5!=0
        if sum(fit)<5:
            n=0
        else:
            m,mask=cv.findHomography(u[fit],v[fit],cv.RANSAC,9)
            n=int(mask.sum())
        row=dict(id=l,folio=f,file=src['file'],pairs=len(u),inliers=n,heldout=0,heldout_close=0,median='',p90='',scale='',matrix='')
        if n>=15:
            resid=np.linalg.norm(apply(m,u[~fit])-v[~fit],axis=1)
            v1=apply(m,[[450,280],[550,280]])
            scale=np.linalg.norm(v1[0]-v1[1])/100
            err=resid[resid<9]/scale
            row.update(heldout=len(resid),heldout_close=len(err),median=np.median(err).round(2),p90=np.percentile(err,90).round(2),scale=round(float(scale),3),matrix=' '.join(map(str,m.ravel().tolist())))
        out.append(row)
        print(list(row.values())[:-1],flush=True)
    write('registration.csv',out)
def matrix(r):return np.array(list(map(float,r['matrix'].split()))).reshape(3,3)
if __name__=='__main__':register()

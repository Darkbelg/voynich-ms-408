from sides import *
# All scale values below are source pixels per front pixel.
def plane(im,kind='green'):
    rgb=np.asarray(im).astype('f')
    red,green,blue=rgb.transpose(2,0,1)
    if kind=='green':
        return np.clip((green-red+15)/44,0,1)
    if kind=='weak':return np.clip((green-red+25)/20,0,1)
    return np.clip((180-red)/100,0,1)
def corr(a,b):
    if np.std(a)*np.std(b)<1e-8:return 0.
    return float(np.corrcoef(a.ravel(),b.ravel())[0,1])
def find(l,source,other,xmin,xmax,top,bot,scales,mode='green'):
    w=next(t for t in windows if t['id']==l)
    x,y=int(w['x']),int(w['y'])
    base=yale(source).crop((xmin,top,xmax,bot))
    sm=ImageOps.mirror(base)
    src=plane(sm,mode)
    ref=np.asarray(Image.open(f'follow/{l}-39.png').resize((W,H))).astype('f') if other=='tx' else 1-plane(Image.open(f'Y/{l}.png'),'weak')
    ref=cv.GaussianBlur(ref,(0,0),5)
    train=ref[:310,:]
    best=(-9,None)
    for k in scales:
        h=cv.resize(src,None,fx=1/k,fy=1/k,interpolation=cv.INTER_LINEAR)
        h=cv.GaussianBlur(h,(0,0),5)
        score=cv.matchTemplate(h[0:h.shape[0]-250],-train,cv.TM_CCOEFF_NORMED)
        _,v,_,(x1,y1)=cv.minMaxLoc(score)
        if v>best[0]:best=v,(x1,y1,k,h[y1:y1+H,x1:x1+W])
    v,(a,b,k,h)=best
    check=corr(-ref[310:],h[310:])
    ix=xmax-1-k*a;iy=top+k*b
    mat=np.array([[-k,0,ix],[0,k,iy],[0,0,1.]])
    out=warp(np.array(yale(source)),mat,1)
    return dict(id=l,scan=source,source_box=f'{xmin} {top} {xmax} {bot}',mode=mode,target=other,scale=k,x0=round(ix,1),y0=round(iy,1),fit=round(v,3),check=round(check,3)),Image.fromarray(out)
def run():
    ext={'A':[(4,1200,2750,420,1730),(2,1200,2750,420,1730)],'B':[(18,880,2610,770,2060),(16,880,2610,770,2060)],'K':[(180,3570,5230,530,1810),(183,780,2440,530,1810),(180,5840,7500,530,1810)],'H':[(130,680,2000,840,1870),(128,840,2490,1050,2340)]}
    out=[];pic=Image.new('RGB',(1800,1120),'white')
    for j,(l,tests) in enumerate(ext.items()):
        for n,(scan,x1,x2,y1,y2) in enumerate(tests):
            scales=[.77,.79,.81,.83,.85] if scan==130 else [.96,.98,1.,1.02,1.04]
            q,im=find(l,scan,'weak' if l=='A' else 'tx',x1,x2,y1,y2,scales)
            out.append(q)
            if n==0:
                ims=[Image.open(f'Y/{l}.png'),Image.open(f'follow/{l}-'+('12' if j==0 else '39')+'.png'),im]
                for k,im2 in enumerate(ims):pic.paste(im2.resize((450,280)),(k*450,280*j))
            elif n==1:pic.paste(im.resize((450,280)),(1350,280*j))
    write('reverse.csv',out)
    pic.save('reverse.jpg',quality=96)
if __name__=='__main__':run()

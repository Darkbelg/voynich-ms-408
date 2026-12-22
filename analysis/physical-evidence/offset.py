from page import *
from reverse import plane,corr
def blur(a,s):return cv.GaussianBlur(a,(0,0),s)
def scoremap(data,mask,model):
    # masked Pearson correlation by convolution
    w=mask.astype('f')
    n=w.sum()
    z=(data-np.sum(data*w)/n)*w
    def cc(m,t):return cv.matchTemplate(m,t,cv.TM_CCORR)
    den=np.sqrt(np.sum(z*z)*np.maximum(1e-4,cc(model**2,w)-cc(model,w)**2/n))
    return np.where(den>1,cc(model,z)/den,0)
def projected():
    a={c:frame('D',c,scale=.2).astype('f') for c in [1,6,7,12,13]}
    h,w=a[1].shape
    ok=(a[1]>900)&(a[6]>1110)
    mask=blur(ok.astype('f'),2)>.4
    def field(c):
        k=ok.astype('f')
        m=(blur(a[c]*k,2)/np.maximum(.05,blur(k,2)))
        return 1-m/(blur(a[c]*k,30)/np.maximum(.05,blur(k,30))+1)
    signals={c:np.clip(field(c),-.3,.3) for c in [7,12,13]}
    y,x=np.indices((h,w))*5
    output=[]
    view=Image.new('RGB',(1400,960),'white')
    for j,c in enumerate([7,12,13]):
        v=np.clip(160-signals[c]*650,0,255).astype('uint8')
        v[~mask]=245
        view.paste(Image.fromarray(v).crop((0,100,450,700)).resize((350,480)),(j*350,0))
    for j,i in enumerate([50,52,48,54]):
        donor=yale(i)
        source=plane(donor.resize((donor.width//5,donor.height//5)))
        source=blur(source[:,::-1],2)
        source=source-blur(source,30)
        for c,s in signals.items():
            tx1,tx2,ty1,ty2=56,444,280,530
            v=scoremap(s[ty1:ty2,tx1:tx2],mask[ty1:ty2,tx1:tx2],source[ty1-36:ty2+36,tx1-50:tx2+50])
            _,fit,_,(u,v0)=cv.minMaxLoc(v)
            dx=50-u;dy=v0-36
            src=np.roll(source,(int(-dy),int(dx)),axis=(0,1))
            pred=src[:h,:w]
            def check(x0,y0,x1,y1):
                valid=mask&(x>=x0)&(x<x1)&(y>=y0)&(y<y1)
                return round(corr(pred[valid],s[valid]),3)
            output.append(dict(source=i,capture=c,xsum=donor.width-1+dx*5,dy=dy*5,training=round(fit,3),upper=check(280,600,2220,1350),D8=check(905,785,1265,1125),lower_left=check(230,2670,1030,3500)))
            if (i==50 and c==7) or (i==52 and c==12):
                ix=donor.width-1+dx*5
                im=ImageOps.mirror(donor.crop((ix-2250,500+dy*5,ix,3500+dy*5))).resize((350,480))
                view.paste(im,(0 if i==50 else 350,480))
                if i==50:
                    view.paste(ImageOps.mirror(donor.crop((ix-1805,785+dy*5,ix-905,1345+dy*5))).resize((700,436)),(700,480))
    write('offset.csv',output)
    view.save('offset.jpg',quality=96)
if __name__=='__main__':projected()

from page import *
from reverse import plane
def field_readout():
    r=next(t for t in selected() if t['id']=='D')
    im=Image.open('Y/D.png')
    x0=905;y0=785;w=360;h=340
    m=np.array(ImageOps.mirror(yale(50).crop((2892-x0-w+1,y0+5,2892-x0+1,y0+5+h))))
    mask=cv.GaussianBlur(plane(m),(0,0),4)
    a=np.array(im.convert('L')).astype('f')[:h,:w]
    keep=(a>172)&(a<225)
    out=[]
    for c in [0,1,6,7,12,13]:
        p=a if c==0 else warp(raw(band('f26r',c)),matrix(r),1)[:h,:w]
        shade=p[keep&(mask>.85)]
        bg=p[keep&(mask<.05)]
        out.append(dict(capture=c,inside_n=len(shade),outside_n=len(bg),inside=np.median(shade),outside=np.median(bg),relative=round(float(np.median(shade)/np.median(bg)),4)))
    write('field-levels.csv',out)
def match_yale():
    out=[];pic=Image.new('RGB',(1400,800),'white')
    for j,(l,x0,y0,x1,y1) in enumerate([('D',635,146,625,159),('I',304,214,300,220)]):
        p=np.asarray(Image.open('Y/'+l+'.png').convert('L'))
        q=np.array(Image.open(f'follow/{l}-1.png').resize((W,H)))
        a,b=x0-50,y0-50
        g=cv.matchTemplate(relief(p)[b-14:b+114,a-14:a+114],relief(q)[b:b+100,a:a+100],cv.TM_CCOEFF_NORMED)
        _,score,_,(x,y)=cv.minMaxLoc(g);x-=14;y-=14
        yr=np.arange(y0,y1+1)
        xr=np.rint(np.linspace(x0,x1,len(yr))).astype(int)
        for k,c in enumerate([0,1,6,7]):
            arr=np.array(p) if not c else np.array(Image.open(f'follow/{l}-{c}.png').resize((W,H)))
            if c==0:arr=np.roll(arr,(-y,-x),axis=(0,1))
            crop=arr[y0-39:y0+41,x0-38:x0+32]
            pic.paste(Image.fromarray(stretch(crop)).resize((350,400)),(k*350,j*400))
            z=arr.astype('f')
            def line(d):
                def sm(offset):return np.mean([z[yr+t,xr+d+offset+s] for t in range(-1,2) for s in range(-1,2)],axis=0)
                return (sm(-6)+sm(6))/2-sm(0)
            out.append(dict(probe=l+'4',capture=c,shift_to_yale=f'{x} {y}',alignment=round(score,3),n=len(yr),positive=np.sum(line(0)>0),median_delta=np.median(line(0)).round(2),left=np.median(line(-12)).round(2),right=np.median(line(12)).round(2)))
    write('local-check.csv',out);pic.save('equal-scale.png')
if __name__=='__main__':field_readout();match_yale()

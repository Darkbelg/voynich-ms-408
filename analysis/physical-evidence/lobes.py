from page import *
from reverse import corr
def lobes():
    b=(1280,135,2020,405)
    uv=frame('E',7,b)
    ir=frame('E',12,b)
    t=cv.GaussianBlur(np.clip((ir.astype('f')-380)/460,0,1)*(uv<230),(0,0),7)
    out=[]
    pic=Image.new('RGB',(1480,810),'white')
    pic.paste(yale(93).crop(b),(0,0))
    pic.paste(Image.fromarray((t*255).astype('uint8')),(740,0))
    for j,i in enumerate([92,94,90,96]):
        # xsum 2570 to 2970, y shift -40 to 100. Stay in the leaf where possible.
        base=ImageOps.mirror(yale(i).crop((550,95,1691,505)))
        a=np.array(base).astype('f')
        m=cv.GaussianBlur(np.clip((a[:,:,1]-a[:,:,0]+22)/22,0,1),(0,0),7)
        for k,template in enumerate([t,cv.GaussianBlur((uv<230).astype('f'),(0,0),7)]):
            score=cv.matchTemplate(m[:,:-370],template[:,:370],cv.TM_CCOEFF_NORMED)
            _,fit,_,(x,y)=cv.minMaxLoc(score)
            test=corr(template[:,370:],m[y:y+270,x+370:x+740])
            out.append(dict(scan=i,model=['pale part','whole leaf'][k],sum_x=2970-x,dy=y-40,first=round(fit,3),second=round(test,3)))
            if k==0:pic.paste(base.crop((x,y,x+740,y+270)),(740*(j%2),270+270*(j//2)))
    pic.save('lobes.jpg',quality=96)
    write('lobes.csv',out)
if __name__=='__main__':lobes()

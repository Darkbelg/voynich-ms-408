from through import *
def layers():
    # look for pale script independently in each box of the lower field
    y=yale(206)
    def soft(im):
        a=np.array(im.convert('L')).astype('f')
        return cv.GaussianBlur(a,(0,0),3)-cv.GaussianBlur(a,(0,0),11)
    tests=[(1580,895),(1080,895),(580,895),(1580,1445),(1080,1445),(580,1445),(1580,1995),(1080,1995),(580,1995),(1580,2545),(1080,2545),(580,2545)]
    out=[];pic=Image.new('RGB',(1500,1200))
    for j,(x0,y0) in enumerate(tests):
        t=np.clip(soft(y.crop((x0,y0,x0+500,y0+400))),-3,3)
        if j in [0,1,2]:pic.paste(Image.fromarray(stretch(t)),(0,400*j))
        for i in [205,203,201,204,207]:
            f=yale(i)
            flip=i!=204
            x,y1=(2675-x0-500 if flip else x0),y0-50
            crop=f.crop((x-135,y1-135,x+635,y1+535))
            if flip:crop=ImageOps.mirror(crop)
            b=soft(crop)
            m=cv.matchTemplate(b,t,cv.TM_CCOEFF_NORMED)
            _,top,_,(u,v)=cv.minMaxLoc(m)
            dx=u-135;dy=v-135
            out.append(dict(x=x0,y=y0,scan=i,mirror=flip,matched_x=x+(-dx if flip else dx),matched_y=y1+dy,dx=dx,dy=dy,score=round(top,4)))
            if i==205 and j<3:
                pic.paste(crop.crop((u,v,u+500,v+400)),(500,400*j))
                pic.paste(y.crop((x0,y0,x0+500,y0+400)),(1000,400*j))
    write('ghosts.csv',out)
    pic.save('ghosts.jpg',quality=96)
if __name__=='__main__':layers()

from sides import *
def detail(im):
    a=np.asarray(im.convert('L')).astype('f')
    b=cv.GaussianBlur(a,(0,0),5)
    return (cv.GaussianBlur(a,(0,0),.9)-b)/np.maximum(b,30)
def aperture():
    y=yale(206)
    a=detail(y.crop((300,190,900,730)))
    rows=[]
    for i in [*range(186,206,2),207]:
        im=yale(i)
        b=detail(im.crop((300,190,900,730)))
        for x1,y1,x2,y2 in [(576,440,629,471),(586,440,626,470),(574,435,626,476)]:
            t=a[y1-190:y2-190,x1-300:x2-300]
            m=cv.matchTemplate(b,t,cv.TM_CCOEFF_NORMED)
            _,top,_,(x,y0)=cv.minMaxLoc(m)
            m[max(0,y0-20):y0+21,max(0,x-20):x+21]=-1
            rows.append(dict(scan=i,folio=ys[i]['yale_label'],template=f'{x1} {y1} {x2} {y2}',matched_x=x+300,matched_y=y0+190,dx=x+300-x1,dy=y0+190-y1,score=round(top,4),next=round(float(m.max()),4)))
    write('aperture-search.csv',rows)
    pic=Image.new('RGB',(1400,580),'white')
    for j,r in enumerate([{'scan':206,'dx':0,'dy':0},*sorted(rows[::3],key=lambda t:-t['score'])[:4]]):
        x,y0=r['dx']+540,r['dy']+380
        print(r)
        im=yale(r['scan']).crop((x,y0,x+116,y0+160))
        pic.paste(im.resize((278,384)),(280*j,0))
        pic.paste(Image.fromarray(stretch(detail(im))).resize((278,384)).crop((0,30,278,210)),(280*j,400))
    pic.save('aperture-comparison.png')
if __name__=='__main__':aperture()

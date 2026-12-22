from sides import *
examples=[(93,980,40,2300,880),(92,350,40,1670,880),(91,980,40,2300,880),(94,350,40,1670,880),(182,200,40,1520,880),(183,1380,40,2700,880),(184,200,40,1520,880),(185,1380,40,2700,880),(206,240,240,900,660),(204,240,240,900,660),(205,1550,240,2210,660)]
def leads():
    pic=Image.new('RGB',(1320,1680))
    for j,(i,x,y,u,v) in enumerate(examples[:8]):
        crop=yale(i).crop((x,y,u,v)).resize((660,420))
        if j%2:crop=ImageOps.mirror(crop)
        pic.paste(crop,(j%2*660,j//2*420))
    pic.save('leads.jpg',quality=96)
    im=Image.new('RGB',(1320,1260))
    for j,(i,x,y,u,v) in enumerate(examples[8:]):
        crop=yale(i).crop((x,y,u,v))
        if j==2:crop=ImageOps.mirror(crop)
        im.paste(crop,(0,j*420))
    l=selected()[-1]
    m=matrix(l)@np.array([[1.,0,10],[0,1,-20],[0,0,1]])
    for j,c in enumerate([1,39,46]):
        src=band('f116v',c)
        a=warp(raw(src),m,1)[:420,:660]
        print(c,np.percentile(a,[0,20,50,90,99,100]),a[210,360])
        im.paste(Image.fromarray(stretch(a)),(660,j*420))
    im.save('opening.png')
if __name__=='__main__':leads()

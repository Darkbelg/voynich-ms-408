from page import *
def transects():
    # Exploratory centre-lines in the apparent spaces, selected in the 365 nm panel.
    lines={'D':(635,146,625,159),'I':(304,214,300,220),'A':(583,299,580,306),'B':(141,128,138,135),'L':(565,297,564,303)}
    rows=[]
    for l,(x0,y0,x1,y1) in lines.items():
        r=next(t for t in selected() if t['id']==l)
        y=np.arange(y0,y1+1)
        x=np.linspace(x0,x1,len(y))
        for c in [7,1,2,3,4,5,6,13]:
            src=band(r['folio'],c)
            m=matrix(r)
            a=raw(src)
            def value(d):
                p=apply(m,np.column_stack([x+d,y]))
                u,v=np.rint(p).astype(int).T
                return np.mean([a[v+j,u+i].astype('f') for i in [-1,0,1] for j in [-1,0,1]],axis=0)
            def trace(d):
                mid=value(d)
                flanks=.5*(value(d-6)+value(d+6))
                return (flanks-mid)/flanks
            gap=trace(0)
            rows.append(dict(probe=l+'4',capture=c,xy=f'{x0} {y0} {x1} {y1}',n=len(y),positive=int((gap>0).sum()),median=round(float(np.median(gap)),4),low=round(float(gap.min()),4),left=round(float(np.median(trace(-12))),4),right=round(float(np.median(trace(12))),4)))
    write('tails.csv',rows)
def stain():
    # compare the head and the stripe at several small inter-stroke boxes
    r=next(t for t in selected() if t['id']=='I')
    boxes={'stripe':[(144,101),(172,186),(156,244)],'head':[(607,271),(657,303),(726,262)],'ground':[(64,104),(80,182),(69,242)]}
    out=[]
    for c in [1,2,3,4,5,6,7,8,9,10,11,12,13]:
        a=warp(raw(band(r['folio'],c)),matrix(r))
        v={k:np.array([np.median(a[y*2:y*2+30,x*2:x*2+30]) for x,y in pts]) for k,pts in boxes.items()}
        for k,b in v.items():
            out.append(dict(id='I',capture=c,area=k,boxes=' | '.join(f'{x} {y} 15 15' for x,y in boxes[k]),values=' '.join(map(str,b)),ratio=round(float(np.median(b)/np.median(v['ground'])),3)))
    write('stain.csv',out)
def extras():
    im=Image.new('RGB',(1400,1030),'white')
    for j,(l,box) in enumerate([('A',(450,2930,2200,3450)),('K',(490,185,1200,735)),('E',(1220,85,2000,525))]):
        for k,c in enumerate([0,7,12,13]):
            a=frame(l,c,box)
            p=Image.fromarray(stretch(a)) if c else Image.fromarray(a)
            if j==0:im.paste(p.resize((700,205)),(k%2*700,k//2*205))
            else:im.paste(p.resize((350,310)),(k*350,410+(j-1)*310))
    im.save('extra.jpg',quality=97)
    pic=Image.new('RGB',(1350,840))
    for j,c in enumerate([0,1,6,7,12,13]):
        if not c:im=Image.open('Y/I.png')
        else:im=Image.open(f'follow/I-{c}.png')
        pic.paste(im.resize((450,280)),(450*(j%3),280*(j//3)))
    for k,i in enumerate([167,168,166]):
        im=yale(i)
        if k:im=ImageOps.mirror(im)
        pic.paste(im.crop((730,555,1630,1115)).resize((450,280)),(450*k,560))
    pic.save('stripe.jpg',quality=96)
def physical():
    r=selected()[-1];out=[]
    for c in [1,6,7,12,13,39,46]:
        a=warp(raw(band('f116v',c)),matrix(r))
        for x,y,key in [(370,195,'opening'),(455,194,'right'),(320,199,'left')]:
            b=a[(y-9)*2:(y+9)*2,(x-9)*2:(x+9)*2]
            out.append(dict(capture=c,area=key,center_x=x+230,center_y=y+260,median=np.median(b)))
    write('opening-levels.csv',out)
if __name__=='__main__':transects();stain();extras();physical()

from sides import *
def pagefit(l):
    cv.setRNGSeed(470)
    i=sides[l][0]
    f=next(r['folio'] for r in selected() if r['id']==l)
    a=raw(band(f,1))
    y=np.array(yale(i).convert('L'))
    b=cv.resize(a,None,fx=.25,fy=.25,interpolation=cv.INTER_AREA)
    t=cv.resize(y,None,fx=.5,fy=.5,interpolation=cv.INTER_AREA)
    u,v=match(sift(t,15000),sift(b,18000))
    u=(u+.5)*2-.5;v=(v+.5)*4-.5
    m,mask=cv.findHomography(u,v,cv.RANSAC,28)
    res=np.linalg.norm(apply(m,u)-v,axis=1)
    print(l,mask.sum(),np.percentile(res[mask.ravel()==1],[50,90]))
    return dict(id=l,folio=f,scan=i,points=len(u),inliers=int(mask.sum()),median_raw=round(float(np.median(res[mask.ravel()==1])),2),matrix=' '.join(map(str,m.ravel().tolist())))
def frame(l,c,box=None,scale=1):
    r=next(t for t in read('pagefit.csv') if t['id']==l)
    i=int(r['scan'])
    if box is None:box=(0,0,int(ys[i]['width']),int(ys[i]['height']))
    x,y,x1,y1=box
    if not c:return np.array(yale(i).crop(box).resize((int((x1-x)*scale),int((y1-y)*scale))))
    a=raw(band(r['folio'],c))
    return cv.warpPerspective(a,matrix(r)@np.array([[1/scale,0,x],[0,1/scale,y],[0,0,1.]]),(int((x1-x)*scale),int((y1-y)*scale)),flags=cv.WARP_INVERSE_MAP|cv.INTER_LINEAR)
def scaled(a):
    t=a[round(.12*a.shape[0]):round(.86*a.shape[0]),round(.11*a.shape[1]):round(.86*a.shape[1])]
    low,high=np.percentile(t,[1,99.5])
    return np.clip((a.astype('f')-low)*215/(high-low)+20,0,255).astype('uint8')
if __name__=='__main__':
    write('pagefit.csv',[pagefit(l) for l in 'AD EIKL'.replace(' ','')])
    pic=Image.new('RGB',(1500,1360))
    for j,c in enumerate([0,7,13,12]):
        im=Image.fromarray(scaled(frame('D',c,scale=.35))) if c else yale(51)
        pic.paste(im.resize((500,680)),(500*(j%3),680*(j//3)))
    for j,c in enumerate([50,52]):
        pic.paste(ImageOps.mirror(yale(c)).resize((500,680)),(500+j*500,680))
    pic.save('D-page.jpg',quality=96)

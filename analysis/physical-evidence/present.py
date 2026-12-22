from register import *
def selected():return [r for r in read('registration.csv') if r['matrix']]
def rgb_crop(r,src,ref):
    # Pillow reads the JPEG raster without applying EXIF rotation.
    a=np.asarray(Image.open(path(src)))
    assert a.shape==(8176,6132,3)
    options=[]
    for rot in (np.array([[0,-1,6131],[1,0,0],[0,0,1]]),np.array([[0,1,0],[-1,0,8175],[0,0,1]])):
        c=warp(a,rot@matrix(r))
        val=np.corrcoef(relief(cv.resize(c[:,:,2],(W,H))).ravel(),relief(cv.resize(ref,(W,H))).ravel())[0,1]
        options.append((val,c,rot))
    return max(options,key=lambda t:t[0])
def main():
    directory=Path('M');directory.mkdir(exist_ok=True)
    inputs=[]
    for r in selected():
        l,f=r['id'],r['folio']
        entries=[band(f,j) for j in [1,6,7]]
        if l=='L':entries[-1]=band(f,13)
        entries+= [b for b in manifest if b['folio']==f and b['group']=='rgb' and ready(b)]
        views=[]
        for src in entries:
            c=src['capture'] or 'RGB'
            q=dict(id=l,folio=f,file=src['file'],group=src['group'],capture=c,code=src['code'],sha256=src['sha256'],url=src['original'],rotation='',rgb_match='')
            if c=='RGB':
                val,img,rot=rgb_crop(r,src,ref)
                q.update(rotation=' '.join(map(str,rot.ravel())),rgb_match=round(val,3))
                print(l,c,round(val,3),flush=True)
                assert val>.18
            else:
                img=stretch(warp(raw(src),matrix(r)))
                if c=='001':ref=img
            inputs.append(q)
            im=Image.fromarray(img)
            im.save(directory/f'{l}-{c}.png')
            views.append(im)
        # One strip per probe with three or four independent views
        stack=Image.new('RGB',(len(views)*300,8*300))
        for j,im in enumerate(views):
            draw(l,im,directory/'temp.png')
            card=Image.open(directory/'temp.png')
            for k in range(8):
                x=k%4*300;y=k//4*300
                stack.paste(card.crop((x,y,x+300,y+300)),(300*j,300*k))
        (directory/'temp.png').unlink()
        for j in range(2):
            stack.crop((0,j*1200,stack.width,(j+1)*1200)).save(directory/f'{l}-cards{j+1}.png')
        context=Image.new('RGB',(1800,1120),'#333333')
        for k,im in enumerate(views):context.paste(im.resize((W,H)),(k%2*W,k//2*H))
        context.save(directory/f'{l}.png')
    write('blind-inputs.csv',inputs)
    with open('M/questions.psv','w') as f:
        f.write('probe|x|y|kind|question\n')
        for r in selected():
            l=r['id']
            for j,t in enumerate(targets(l)):
                f.write(l+str(j+1)+'|'+'|'.join(list(t.values())[1:])+'\n')
if __name__=='__main__':main()

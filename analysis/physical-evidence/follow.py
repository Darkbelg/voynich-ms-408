from sides import *
from collections import defaultdict
def metric(a,b):
    # align central template inside ±16 pixels at display scale (2x Yale)
    def edge(c):return relief(cv.GaussianBlur(c,(0,0),1.2))
    t=edge(a)[100:-100,100:-100]
    v=cv.matchTemplate(edge(b)[84:-84,84:-84],t,cv.TM_CCOEFF_NORMED)
    _,score,_,(x,y)=cv.minMaxLoc(v)
    return (x-16)/2,(y-16)/2,round(score,3)
def follow():
    Path('follow').mkdir(exist_ok=True)
    inputs=[];rawloc=[]
    for r in selected():
        l,f=r['id'],r['folio']
        im=Image.open('Y/'+l+'.png')
        pic=Image.new('RGB',(1800,1120),'#333333')
        pic.paste(im.resize((600,373)),(0,0))
        for j,c in enumerate([1,6,7,12,13,39,46],1):
            if c>=39 and not any(t['group']=='raw' and t['folio']==f and t['capture']=='039' for t in manifest):continue
            src=band(f,c)
            m=matrix(r)
            a=warp(raw(src),m)
            if c==1:
                ref=a
                for k,t in enumerate(targets(l)):
                    x,y=apply(m,[[int(t['x']),int(t['y'])]])[0]
                    rawloc.append(dict(probe=l+str(k+1),folio=f,capture='001',x=round(float(x),1),y=round(float(y),1)))
            x,y,q=metric(ref,a)
            inputs.append(dict(id=l,folio=f,file=src['file'],capture=src['capture'],code=src['code'],sha256=src['sha256'],url=src['original'],dx=x,dy=y,NCC=q))
            view=Image.fromarray(stretch(a))
            view.save(f'follow/{l}-{c}.png')
            pic.paste(view.resize((600,373)),(j%3*600,j//3*373))
        pic.resize((1350,840)).save('follow/'+l+'.jpg',quality=94)
        print(l,flush=True)
    write('follow-inputs.csv',inputs);write('raw-points.csv',rawloc)
def plate(name,items,views,width=280):
    dst=None
    for j,(l,x,y,w,h) in enumerate(items):
        hh=round(width*h/w)
        if dst is None:dst=Image.new('RGB',(width*len(views),hh*len(items)))
        for k,c in enumerate(views):
            p=Path(f'follow/{l}-{c}.png') if c else Path(f'Y/{l}.png')
            if not p.exists():continue
            im=Image.open(p)
            a=1 if c==0 else 2
            tile=im.crop((x*a,y*a,(x+w)*a,(y+h)*a))
            dst.paste(tile.resize((width,hh)),(width*k,hh*j))
    dst.save(name+'.png')
if __name__=='__main__':
    follow()
    plate('arches',[('D',594,94,76,100),('I',264,160,76,100),('A',542,236,76,100),('B',98,59,76,100),('L',518,225,76,100)],[0,1,6,7,13],240)
    plate('crossings',[('B',390,278,168,170),('D',383,356,168,170),('E',558,293,168,170),('I',296,246,168,170),('L',423,153,168,170)],[0,1,6,7,13],270)

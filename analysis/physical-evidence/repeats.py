"""Follow-up on details where shading and overlap could matter."""
from follow import *
from diagnostics import *
def repeats(append=False):
    items=[('D',592,88),('I',254,147),('B',396,300),('D',391,378),('L',303,128),('L',478,159)]
    cs=[1,23,31,7,29,37]
    plate=Image.new('RGB',(6*222,len(items)*222),'#303030');out=[]
    if append:
        out=read('repeats.csv')
        plate=Image.open('repeats.png').convert('RGB')
    for l in dict.fromkeys(t[0] for t in items):
        r=next(t for t in selected() if t['id']==l)
        ref=None
        for k,c in enumerate(cs):
            b=band(r['folio'],c)
            if not ready(b) or any(t['id']==l and int(t['capture'])==c for t in out):continue
            a=warp(raw(b),matrix(r))
            if ref is None:ref=a if k==0 else warp(raw(band(r['folio'],1)),matrix(r))
            dx,dy,q=metric(ref,a)
            for j,(letter,x,y) in enumerate(items):
                if letter!=l:continue
                piece=a[2*y:2*y+264,2*x:2*x+264]
                plate.paste(Image.fromarray(stretch(piece)).resize((222,222)),(222*k,222*j))
            rec=dict(id=l,folio=r['folio'],file=b['file'],capture=c,sha256=b['sha256'],dx=dx,dy=dy,NCC=q,n='',positive='',relative='')
            if l in 'DI':
                x0,y0,x1,y1=(635,146,625,159) if l=='D' else (304,214,300,220)
                yy=np.arange(y0,y1+1);xx=np.linspace(x0,x1,len(yy))
                y=np.rint(2*(yy+dy)).astype(int);x=np.rint(2*(xx+dx)).astype(int)
                def val(d):return np.mean([a[y+j,x+i+2*d].astype('f') for i in [-1,0,1] for j in [-1,0,1]],axis=0)
                contrast=1-2*val(0)/(val(-6)+val(6))
                rec.update(n=len(yy),positive=int((contrast>0).sum()),relative=round(float(np.median(contrast)),3))
            out.append(rec)
    out.sort(key=lambda t:('DIBL'.index(t['id']),cs.index(int(t['capture']))))
    write('repeats.csv',out);plate.save('repeats.png')
if __name__=='__main__':repeats()

"""Exploratory retrieval, without reading names or text. Run from any directory."""
from pathlib import Path
import csv
import gzip
import hashlib
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image, ImageFilter

OUT = Path(__file__).resolve().parent
SHELF = OUT.parents[1] / 'manuscript-shelf'
HERB = OUT.parents[1] / 'herbal-index'
ROOT = OUT.parents[2]


def rows(p):
    with open(p) as f:
        return list(csv.DictReader(f, delimiter='\t'))


def table(name, header, data):
    with open(OUT/name, 'w') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(header.split())
        w.writerows(data)


Y = [{k:r[k] for k in ('id', 'scan', 'image','position','folio','box','url','sha256')}
     for r in rows(HERB/'voynich.tsv')]
P = rows(OUT.parent/'inputs/views.tsv')
BOOKS = list(dict.fromkeys(r['id'] for r in P))
assert len(Y)==372 and len(P)==2854 and len(BOOKS)==15
assert {r['id'] for r in Y}==({f'H{i:03}' for i in range(1,135)} |
                              {f'F{i:03}' for i in range(1,242) if i not in (39,217,228)})


def scale(a,w,h):
    return np.asarray(Image.fromarray(a.astype('f')).resize((w,h),Image.Resampling.BILINEAR))


def clip(a):
    return np.clip(a,0,1)


def box(a,radius):
    im=Image.fromarray(np.uint8(255*clip(a)))
    return np.asarray(im.filter(ImageFilter.BoxBlur(radius)),dtype='f')/255


def mask(im):
    """Use pale page colour as approximate white balance. Cues can also mark text."""
    a=np.asarray(im,dtype='f')
    white=np.percentile(a[::3,::3],80,axis=(0,1)).astype('f')
    r,g,b=(a*220/white.clip(min=90)).transpose(2,0,1)
    # foliage, warm paint, cool paint, dark strokes. Reject near-neutral parchment.
    green=clip((g-r-11)/26)*clip((g-b+14)/18)
    warm=clip((np.maximum(r-g, (r-b)*.7)-12)/27)
    blue=clip((b-g-10)/30)*clip((b-r-5)/25)
    dark=clip((166-(r+g+b)/3)/78)
    colour=np.maximum.reduce([green,warm,blue])
    # Thin dark strokes amid pale surroundings are often lettering.
    thick=box(dark,3)
    dark*=.15+.85*clip((thick-.17)*3.5)
    plant=np.maximum(colour,dark)
    return np.stack((plant,green,warm,blue,dark))


def bound(m):
    """Estimate occupied extent from smoothed mass in projections."""
    def span(p):
        c=np.cumsum(p)
        if c[-1]<1:
            return 0,len(p)
        a,b=np.searchsorted(c,c[-1]*np.array([.012,.988]))
        return max(0,a-1),min(len(p),b+2)
    x0,x1=span(m.sum(0))
    y0,y1=span(m.sum(1))
    return x0,y0,x1,y1


def unit(v):
    v=np.ravel(v)
    return v/max(np.linalg.norm(v),1e-5)


def pattern(s):
    """Relative outline and local directions in each section."""
    de=np.gradient(s)
    gy,gx=de
    # Soft orientation counts for near-horizontal, vertical and both diagonals.
    u=np.abs(gx)-np.abs(gy)
    d=np.minimum(np.abs(gx),np.abs(gy))*1.41
    hist=[np.maximum(0,u),np.maximum(0,-u),d*(gx*gy>0),d*(gx*gy<=0)]
    orient=np.stack([scale(o,4,4) for o in hist])
    outline=scale(s,10,12)
    return np.concatenate([unit(outline-outline.mean())*.76,
                           unit(outline)*.35,unit(orient)*.55])


def feature(arr,part):
    _,h,w=arr.shape
    a,b,c,d=part
    x0,y0,x1,y1=round(w*a),round(h*b),round(w*c),round(h*d)
    window=arr[:,y0:y1,x0:x1]
    sub=window[0]
    # Reduce shadows and stray lettering at edges of proposed window.
    def taper(n):
        return np.minimum(1,np.sin(np.linspace(0,np.pi,n)) * 4 + .05)
    local=sub*taper(sub.shape[0])[:,None]*taper(sub.shape[1])
    i,j,k,l=bound(local**4)
    m,g,r,b,dark=window[:,j:l,i:k]
    s=scale(m,64,80)
    paint=np.array([[ch[:len(ch)//3].sum(),ch[len(ch)//3:len(ch)*2//3].sum(),
                     ch[len(ch)*2//3:].sum()] for ch in [g,r,b,dark]])
    aspect=np.log((k-i)/(l-j))
    stats=np.array([aspect, s.mean()*4, np.abs(s-s[:,::-1]).mean()*4,
                    np.abs(np.diff(s,axis=0)).mean()*16,
                    np.abs(np.diff(s,axis=1)).mean()*16])
    # Fit the composition, then examine upper and lower areas separately.
    def focus(v):
        x,y,X,Y=bound(v*v)
        return pattern(scale(v[y:Y,x:X],48,48))
    return ((x0+i,y0+j,x0+k,y0+l), np.concatenate([
        unit(pattern(s))*np.sqrt(.36),unit(focus(s[:53]))*np.sqrt(.22),
        unit(focus(s[53:]))*np.sqrt(.18),unit(np.sqrt(paint))*np.sqrt(.12)
        ]),stats, float(m.mean()))


def prepare(q):
    is_y=q<len(Y)
    row=Y[q] if is_y else P[q-len(Y)]
    name=row['id']
    path=HERB/'views'/(name+'.jpg') if is_y else SHELF/row['image']
    digest=hashlib.sha256(path.read_bytes()).hexdigest()
    if not is_y:
        assert digest==row['image_sha256']
    with Image.open(path) as im:
        size=im.size
        im.draft('RGB',(205,280))
        im.thumbnail((330,396),Image.Resampling.LANCZOS)
        arr=mask(im.convert('RGB'))
    _,h,w=arr.shape
    # Keep narrow margins on Yale details, wider for borders on bound books.
    if is_y:
        parts={'all':(.08,.06,.92,.94) if name.startswith('F') else (.115,.055,.925,.94)}
    elif name in ['sloane4016','ljs475']:
        parts={'all':(.113,.085,.89,.916),'L':(.11,.085,.53,.916),'R':(.47,.085,.89,.916)}
        for side,a,c in [('L',.11,.53),('R',.47,.89)]:
            parts[side+'T']=(a,.085,c,.545)
            parts[side+'B']=(a,.46,c,.916)
    else:
        parts={'all':(.15,.094,.85,.89)}
    out=[]
    for label,part in parts.items():
        bb,feat,stats,density=feature(arr,part)
        box=','.join(str(round(x*d)) for x,d in zip(bb,(size[0]/w,size[1]/h)*2))
        out.append((label,box,feat,stats,density,digest))
    return out


def compare_windows(records,n):
    features=np.stack([r[2] for r in records])
    stats=np.stack([r[3] for r in records])
    scores=features[:n]@features[n:].T
    # Supplement similarity with agreement in density, aspect, symmetry and detail.
    delta=(stats[:n,None,:]-stats[None,n:,:])/np.array([.47,.59,.56,.63,.63])
    scores+=.12*np.mean(np.exp(-.5*delta**2),axis=-1)
    return scores


def evaluate():
    with ProcessPoolExecutor(4) as pool:
        result=list(pool.map(prepare,range(len(Y)+len(P)),chunksize=12))
    records=[a for r in result for a in r]
    n=len(Y)
    scores=compare_windows(records,n)
    starts=np.cumsum([0]+[len(r) for r in result[n:]])
    best=np.maximum.reduceat(scores,starts[:-1],axis=1)
    pick=np.zeros(best.shape,dtype=int)
    for k,(i,j) in enumerate(zip(starts,starts[1:])):
        if j>i+1:
            pick[:,k]=scores[:,i:j].argmax(1)
    assert np.isfinite(best).all()
    return np.round(best,6),pick,result


def report(best,pick,result):
    n=len(Y)
    table('yale.tsv','id folio position scan image original_box url original_sha256 screen_box_in_jpg jpg_sha256',
          [[a[k] for k in ('id','folio','position','scan','image','box','url','sha256')]+[r[0][1],r[0][5]]
           for a,r in zip(Y,result)])
    table('windows.tsv','book view label image original source_url region screen_box_in_image density',
          [[p[k] for k in ('id','view','label','image','original','source_url')]+[a,b,f'{density:.4f}']
           for p,r in zip(P,result[n:]) for a,b,_,_,density,_ in r])
    # The compressed matrix uses original view order for columns. First row contains keys.
    def key(p):
        return p['id']+'-'+p['view']
    with gzip.GzipFile(OUT/'scores.tsv.gz','wb',mtime=0) as f:
        f.write(('id\t'+'\t'.join(map(key,P))+'\n').encode())
        for row,v in zip(Y,best):
            f.write((row['id']+'\t'+'\t'.join(f'{a:.6f}' for a in v)+'\n').encode())
    data=[]
    coverage=[]
    ranks=np.argsort(np.argsort(-best,axis=1,kind='stable'),axis=1,kind='stable')+1
    reverse=np.argsort(np.argsort(-best,axis=0,kind='stable'),axis=0,kind='stable')+1
    for book in BOOKS:
        js=np.array([i for i,p in enumerate(P) if p['id']==book])
        assert [int(P[j]['view']) for j in js]==list(range(1,len(js)+1))
        coverage.append([book,len(js),n,len(js)*n,sum(len(result[n+j]) for j in js),
                         int((ranks[:,js]==1).sum()),int((ranks[:,js]<=10).sum())])
        for i,y in enumerate(Y):
            for r,j in enumerate(js[np.argsort(-best[i,js],kind='stable')[:10]],1):
                p=P[j]
                region,bb,*_=result[n+j][pick[i,j]]
                data.append([y['id'],book,p['view'],p['label'],r,ranks[i,j],reverse[i,j],
                             f'{best[i,j]:.6f}',region,bb])
    table('coverage.tsv','book views yale pairs windows winners top_ten',coverage)
    table('ranks.tsv','id book view label book_rank global_rank reverse_rank score region screen_box_in_image',
          sorted(data,key=lambda d:(d[0],d[5])))


if __name__=='__main__':
    report(*evaluate())

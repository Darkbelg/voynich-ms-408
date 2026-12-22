"""Generate alternative extents on released 01 views. Run inside 03-boundaries."""
from pathlib import Path
import math, csv, json, sys, re
from collections import defaultdict
import numpy as np
from PIL import Image, ImageFilter
from scope import assignments, outstanding

ROOT = Path('../01-orientation')
sys.path.insert(0,str(ROOT))
from geometry import to_source


def table(folder, name):
    with (folder / (name+'.csv')).open(newline='') as fh:
        return list(csv.DictReader(fh))


def intervals(on):
    edges = np.flatnonzero(np.diff(on, prepend=False, append=False)).tolist()
    return list(zip(edges[::2],edges[1::2]))


def labels(mask, cyclic):
    """Eight-neighbour connectivity on the unrolled dark mask, including seam."""
    height, width = mask.shape
    yy, xx = np.nonzero(np.diff(mask, axis=1, prepend=False, append=False))
    parent = list(range(1+len(xx)//2))
    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    runs = [[] for _ in range(height)]
    for i,(y,x,b) in enumerate(zip(yy[::2].tolist(),xx[::2].tolist(),xx[1::2].tolist()),1):
        runs[y].append((x,b,i))
    out = np.zeros(mask.shape,dtype=np.int32)
    prev = []
    for y,row in enumerate(runs):
        j=0
        for a,b,i in row:
            out[y,a:b]=i
            while j<len(prev) and prev[j][1]<a:
                j+=1
            k=j
            while k<len(prev) and prev[k][0]<=b:
                parent[root(prev[k][2])]=root(i)
                k+=1
        if cyclic and row:
            if row[0][0]==0 and row[-1][1]==width:
                parent[root(row[0][2])]=root(row[-1][2])
            if prev:
                for left,right in ((prev,row),(row,prev)):
                    if left[0][0]==0 and right[-1][1]==width:
                        parent[root(left[0][2])]=root(right[-1][2])
        prev=row
    return np.asarray([root(i) for i in range(len(parent))],dtype=np.int32)[out]


def guides(mask, kind, half, cyclic):
    """Follow local maxima in the low-band density, without a spacing model."""
    h,w=mask.shape
    if kind=='spiral':
        return [[(0,88),(w,88)]]
    xedges=np.rint(np.linspace(0,w,1+max(1,round(w/134)))).astype(int)
    paths=[]
    active=[]
    for a,b in zip(xedges,xedges[1:]):
        x=int((a+b)//2)
        window=mask[:,max(0,x-116):x+116]
        profile=np.convolve(window.sum(axis=1), np.ones(min(19,h)),mode='same')
        lower=max(25,0.95*window.shape[1])
        peaks=[]
        if kind=='ring':
            dist=np.abs(np.arange(h)-h//2)
            profile[dist>half]=0
            profile=profile/(1+(dist/max(32,half*.7))**2)
            lower=0
        while profile.max()>lower:
            y=int(profile.argmax())
            peaks.append(y)
            if kind=='ring':
                break
            profile[max(0,y-42):y+43]=0
        if kind=='ring' and not peaks:
            peaks=[h//2]
        candidates=sorted((abs(p[-1][1]-y),i,y) for i,p in enumerate(active) for y in peaks)
        used,matched=set(),set()
        nxt=[]
        for delta,i,y in candidates:
            if (delta>28 and kind!='ring') or i in used or y in matched:
                continue
            active[i].append((x,y))
            used.add(i)
            matched.add(y)
            nxt.append(active[i])
        for y in peaks:
            if y not in matched:
                p=[(x,y)]
                paths.append(p)
                nxt.append(p)
        active=nxt
    result=[]
    for p in paths:
        l=0 if p[0][0]<105 else p[0][0]-67
        r=w if w-p[-1][0]<105 else p[-1][0]+67
        left,right=p[0][1],p[-1][1]
        if cyclic:
            left=right=round((left+right)/2)
        result.append([(l,left)]+p+[(r,right)])
    return result


def map_view(r,arc,spiral=None):
    if spiral is not None:
        cols=np.arange(len(spiral))+.5
        x,y,vx,vy=np.asarray([[float(t[k]) for t in spiral] for k in ('x','y','vx','vy')])
        def convert(u,v):
            return (np.interp(u,cols,x)+(v-88)*np.interp(u,cols,vx),
                    np.interp(u,cols,y)+(v-88)*np.interp(u,cols,vy))
        return convert
    offset=int(arc['u_offset']) if arc else 0
    return lambda u,v: to_source(r,u+offset,v)


def band_runs(strip,top,bottom,minimum,offset):
    return [(a+offset,b+offset) for a,b in intervals(strip[top:bottom].sum(axis=0)>=minimum)]


def trace(path, lab, weak, convert, offset, cyclic, frame, owners, known, line_id):
    start,end=path[0][0],path[-1][0]
    u=np.arange(start,end)
    guide=np.interp(u+.5,*zip(*path))
    ys=guide.astype(int)[None,:]+np.arange(-60,45)[:,None]
    valid=(ys>=0)&(ys<lab.shape[0])
    rows=ys.clip(0,lab.shape[0]-1)
    strip=lab[rows,u]*valid
    mask=strip>0
    core=mask[48:72]
    primary=band_runs(mask,48,72,2,start)
    if not primary:
        return None
    profiles=dict(high=band_runs(mask,0,48,2,start),low=band_runs(mask,72,105,2,start),
                  wide=band_runs(mask,0,105,2,start),thin=band_runs(mask,48,72,1,start),
                  faint=band_runs(weak[rows,u]&valid,48,72,2,start),
                  narrow=band_runs(mask,54,66,2,start))
    xe=np.arange(start,end+1)
    X,Y=convert(xe,np.interp(xe,*zip(*path)))
    arc=np.concatenate(([0.],np.cumsum(np.hypot(np.diff(X),np.diff(Y)))))
    length=float(arc[-1])
    W,H=frame
    body=[]
    # Project actual mask pixels to source sampling cells. Retain the first owner.
    iy,ix=np.nonzero(core)
    px,py=convert(start+ix+.5,ys[48+iy,ix]+.5)
    good=(px>=0)&(py>=0)&(px<W)&(py<H)
    ix=ix[good]
    px,py=px[good].astype(int),py[good].astype(int)
    order=ix.argsort()
    px,py,ix=px[order],py[order],ix[order]
    edges=np.asarray(primary)-start
    bounds=np.searchsorted(ix,edges)
    for (a,b),(j,k) in zip(primary,bounds):
        if j==k:
            continue
        x,y=px[j:k],py[j:k]
        prev=owners[y,x]
        shared=[int(t) for t in np.unique(prev) if t]
        owners[y,x]=np.where(prev,prev,known[0])
        box=[int(x.min()),int(y.min()),int(x.max()+1),int(y.max()+1)]
        anchors=sorted(set(np.unique(strip[48:72,a-start:b-start]).tolist())-{0})
        flags=[]
        if a==start or b==end or not valid[48:72,a-start:b-start].all():
            flags.append('cut')
        if a==start and cyclic or b==end and cyclic:
            flags.append('seam')
        if b-a<3: flags.append('speck')
        if any(t<0 for t in shared): flags.append('repeat-risk')
        body.append(dict(u=[a,b],box=box,components=anchors,flags=flags,
                         overlaps=[known[1][abs(t)] for t in shared]))
    if not body: return None
    pairs=list(zip(body,body[1:]))
    if cyclic: pairs.append((body[-1],body[0]))
    totals=[]
    for key in ('high','low','thin','faint','wide','narrow'):
        occupied=np.zeros(end-start+1,dtype=np.int32)
        for t,s in profiles[key]:
            occupied[t-start+1:s-start+1]=1
        totals.append(np.cumsum(occupied))
    between=[]
    for i,(p,q) in enumerate(pairs):
        a,b=p['u'][1]-start,q['u'][0]-start
        seam=i==len(body)-1
        gap=arc[b]-arc[a]+(length if seam else 0)
        cover=[int(ct[b]-ct[a]+(ct[-1] if seam else 0)) for ct in totals]
        between.append(dict(gap=round(float(gap),3),cover=cover,
                            shared=sorted(set(p['components'])&set(q['components']))))
    return dict(id=line_id,path=path,length=round(length,3),closed=cyclic,
                body=body,between=between,profiles=profiles)


def analyze(r, frame, rings, owners, index, references, spiral=None):
    key=r['id']
    arc=rings.get(key) if spiral is None else None
    kind=r['kind'] if spiral is None else 'spiral'
    view='development/spiral.png' if spiral is not None else (arc or r)['view']
    cyclic=bool(arc and view==r['view'])
    with Image.open(ROOT/view) as image:
        gray=image.convert('L')
        # Normalize the local background over non-padding pixels only.
        raw=np.asarray(gray)
        weights=Image.fromarray(((raw<255)*255).astype(np.uint8))
        signal=Image.fromarray(np.where(raw==255,0,raw).astype(np.uint8))
        avg=np.asarray(signal.filter(ImageFilter.BoxBlur(12)),dtype=np.float32)
        fraction=np.asarray(weights.filter(ImageFilter.BoxBlur(12)))
        difference=avg*255/np.maximum(fraction,1)-np.asarray(gray.filter(ImageFilter.BoxBlur(1)))
        black=np.asarray(gray)<248
    # Cut once at the ring seam. Partial strip flanks are retained as context.
    offset=int(r['overlap']) if cyclic else 54 if arc else 0
    stop=gray.width-offset
    diff=difference[:,offset:stop]
    mask=(diff>=19)&black[:,offset:stop]
    weak=(diff>=11)&black[:,offset:stop]
    convert=map_view(r,arc,spiral)
    lab=labels(mask,cyclic)
    lines=[]
    prefix='b-'+key+('-spiral' if spiral is not None else '')
    for path in guides(mask,kind,int(r['halfheight'] or 0),cyclic):
        name=prefix+'-'+str(path[0][0]+offset)+'-'+str(path[0][1])
        serial=len(index)
        index.append(name)
        flagged=key in references or bool(r['duplicate']) or spiral is not None
        row=trace(path,lab,weak,lambda u,v:convert(u+offset,v),offset,cyclic,frame,owners,
                  (-serial if flagged else serial,index),name)
        if row: lines.append(row)
    cross=defaultdict(set)
    for line in lines:
        for p in line['body']:
            for c in p['components']:
                cross[c].add(line['id'])
    used=np.zeros(mask.shape,dtype=bool)
    for line in lines:
        path=line['path']
        for p in line['body']:
            a,b=p['u']
            x=np.arange(a,b)
            y=np.interp(x+.5,*zip(*path)).astype(int)
            used[(y[None,:]+np.arange(-12,12)[:,None]).clip(0,mask.shape[0]-1),x]=True
    return dict(id=prefix,scan=int(r['scan']),image_id=r['image_id'],panel=r['panel'],
                parent_ids=[key] if not spiral else ['s158-022','s158-023'],
                box=[int(r[k]) for k in ('x0','y0','x1','y1')],source=str(ROOT/r['source']),
                view=str(ROOT/view),kind=kind,u_trim=offset,u_parent=int(arc['u_offset']) if arc else 0,
                ccw=float(r['ccw']) if r['ccw'] and not spiral else None,basis=r['basis'],
                alternative=r['alternative'],state=r['state'],duplicate=r['duplicate'],repeat_of=references.get(key),
                interruption=bool(re.search('interrupt|paint|leaf |leaves|stem |flower|illus|drawing|blot|hole|fold|clipp|occlu|edge',r['basis'],re.I)),
                dark_pixels=int(mask.sum()),outside=int((mask&~used).sum()),reading_order=None,lines=lines,
                cross={c:sorted(ids) for c,ids in cross.items() if len(ids)>1})


def build():
    assert (ROOT/'development-ready.md').is_file()
    folder=ROOT/'development'
    output=Path('development')
    frames=assignments()
    scans=table(folder,'scans')
    regions=table(folder,'regions')
    assert not outstanding(frames,scans,regions,[])[0]
    rings={r['id']:r for r in table(folder,'rings')}
    refs={r['id']:r['related'] for r in table(folder,'repeats')}
    coverage=[]
    with (output/'relations.jsonl').open('w') as stream:
        for s in scans:
            n=int(s['scan'])
            W,H=int(s['width']),int(s['height'])
            owners=np.zeros((H,W),dtype=np.int32)
            index=[None]
            fields=dict(scan=n,image_id=s['image_id'],method='01 layout only outside released views',
                        parent_id=s['id'],box=[0,0,W,H],panel=s['panel'],state='unexamined',
                        reason='Frame default for 03 boundary work, see region and reader exceptions',
                        evidence=[str(ROOT/s['source']),str(ROOT/s['overlay'])])
            coverage.append(fields)
            batch=[r for r in regions if r['parent_id']==s['id']]
            batch.sort(key=lambda r:(bool(r['duplicate']),r['id']))
            for r in batch:
                record=analyze(r,(W,H),rings,owners,index,refs)
                stream.write(json.dumps(record,separators=(',',':'))+'\n')
                coverage.append(dict(fields,parent_id=r['id'],panel=r['panel'],box=record['box'],
                    method='automatic '+record['kind']+' profiles',state='unresolved',
                    reason='Candidate extents only' if record['lines'] else 'No qualifying band',
                    evidence=[record['source'],record['view']],record=record['id'],
                    guides=len(record['lines']),outside=record['outside'],dark_pixels=record['dark_pixels']))
            if n==158:
                r=next(r for r in batch if r['id']=='s158-022')
                extra=analyze(r,(W,H),rings,owners,index,refs,table(folder,'spiral'))
                stream.write(json.dumps(extra,separators=(',',':'))+'\n')
            if n%25==0:print(n,flush=True)
    assert outstanding(frames,scans,regions,coverage)==([],[])
    with (output/'coverage.jsonl').open('w') as fh:
        for row in coverage:
            fh.write(json.dumps(row,separators=(',',':'))+'\n')


if __name__=='__main__':
    build()

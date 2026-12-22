"""Edition 18 input, margin geometry and eligibility. No dependence on end labels."""
from collections import Counter, defaultdict
from dataclasses import dataclass
from hashlib import sha256
from itertools import groupby, pairwise
from pathlib import Path
from statistics import median, mean

from ..model import book, rows, HERE, RESERVE, PARTS, table, write, fold
from ..switch14.predict import leaf
from ..distances.find import full, gap

OUT=HERE/'twosides19'
ROOT=HERE.parents[2]
SHA='bcf2100f8ecfa389523ce62b5de5da4604e815209c734d3d4f357ea1a2bd173d'
STAR=set(range(183,206))-{202,203}
SCANS=set(range(3,207))-PARTS-{129,130}
HELD={leaf(s) for s in RESERVE}
def band(s):return 0 if leaf(s) in HELD else fold(leaf(s))
def edition():
    if sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()==SHA:return book()
    from ..carry.previous import pages
    return pages('edition18')
def ids(items):return ' '.join(map(str,items))
def box(u):return ids(f(x.box[j] for x in u) for j,f in enumerate((min,min,max,max)))
def mark(rr):
    coords={}
    for s in STAR:
        g={}
        for r in rr[s]:
            if r.kind!='line':continue
            u=r.sites
            ys=[mean(t[5][1::2]) for a in u for t in a.ms]
            g[r.n]=(min(a.box[0] for a in u),mean(u[0].box[1::2]),median(mean(a.box[1::2]) for a in u[:3]),median(ys[1:6] or ys[:1]),max(a.box[2] for a in u))
        left=median(z[0] for z in g.values())
        edge=sorted(z[4] for z in g.values())[(9*len(g)-1)//10]
        coords[s]=g,left,edge
    candidates={}
    cut=set()
    out=[]
    for t in table(ROOT/'analysis/blocks/tests/stars.tsv'):
        s=int(t['scan'])
        g,left,edge=coords[s]
        chosen=set()
        reject=set()
        z={}
        for reader in ('a','b'):
            x,y=float(t['x_'+reader]),float(t['y_'+reader])
            for i,k in enumerate(['first','three','parts'],1):
                (d,r),(e,h)=sorted((abs(y-u[i]),r) for r,u in g.items() if x-50<=u[0]<=left+300)[:2]
                chosen.add(r if d<=55 and e-d>15 else None)
                reject.update([r,h])
                z[reader+'_'+k]=ids([r,d,h,e-d])
        target=next(iter(chosen)) if len(chosen)==1 else None
        if target is None:cut.update((s,n) for n in reject)
        else:
            assert (s,target) not in candidates
            candidates[s,target]=t
        out.append(dict(scan=s,order=t['order'],x=t['x'],y=t['y'],target=target,**z))
    for t in out:t['retained']=int(bool(t['target']) and (t['scan'],t['target']) not in cut)
    write(OUT/'alignment.tsv',out)
    return coords,candidates,cut
@dataclass
class Break:
    role:str
    a:tuple
    b:tuple
    n:int
    m:int
    info:dict

def exposure():
    packet={int(t['ink']) for name in ('restart18','doublerow18') for t in table(HERE/name/'observations.tsv')}
    masks=set()
    for t in table(HERE/'fresh18/sites.tsv'):
        i=int(t['ink'])
        if int(t['packet']):packet.add(i)
        if int(t['mask']):masks.add(i)
    return packet,masks

def extract(ps,rr,geo,mode,save=True):
    coords,marked,blocked=geo
    packet,masks=exposure()
    data=defaultdict(list)
    windows=defaultdict(list)
    forms={}
    def key(u):
        a=tuple(full(x) for x in u)
        return tuple(forms.setdefault(z,len(forms)) for z in a)
    for s in sorted(SCANS):
        p=ps[s-1]
        grade=lambda x:p['evidence'][x.idx]
        def good(r):
            return r is not None and r.kind=='line' and not r.bad and not r.unsure and r.n not in p.get('detachedRows',[])
        def build(u):
            d=[None]+[gap(a,b) for a,b in pairwise(u)]+[None]
            cuts=[0]+[i for i in range(1,len(u)) if (grade(u[i-1])[0]=='space' if mode=='book' else d[i]>=15)]+[len(u)]
            for i,j in pairwise(cuts):
                v=u[i:j]
                bounds=[x for x in d[i:j+1] if x is not None]
                yield v if 2<=len(v)<=8 and all(x.codes for x in v) and all(-25<=x<=150 for x in bounds) else None
        def add(kind,r,q,a,b,unused='',star=None):
            u=a+b
            info=dict(mode=mode,scan=s,folio=p['label'],band=band(s),kind=kind,row=r.n,next=q.n,
                      first=a[0].ink,cut=a[-1].ink,start=b[0].ink,last=b[-1].ink,boxA=box(a),boxB=box(b),
                      n=len(a),m=len(b),inks=ids(x.ink for x in u),packet=sum(x.ink in packet for x in u),
                      priorMask=sum(x.ink in masks for x in u),open=sum(grade(x)[1]=='open' for x in a[:-1]+b[:-1]),
                      blank=unused,star_x=(star or {}).get('x',''),star_y=(star or {}).get('y',''))
            data[s,kind].append(Break(kind,key(a),key(b),r.n,q.n,info))
        edges={}
        for r in rr[s]:
            if not good(r):continue
            for _,u in groupby(r.sites,key=lambda a:a.seg):
                u=list(u)
                g=list(build(u))
                if len(g)>=2:
                    if u[0] is r.sites[0]:edges[r,0]=g[0]
                    if u[-1] is r.sites[-1]:edges[r,1]=g[-1]
                for i in range(1,len(g)-4):
                    quad=g[i:i+4]
                    if all(quad):windows[band(s)].append(tuple(map(key,quad)))
                for i in range(1,len(g)-2):
                    if not g[i]:continue
                    if g[i+1]:add('inside',r,r,g[i],g[i+1])
                    if i+3<len(g) and g[i+2] and g[i+1]:add('skip',r,r,g[i],g[i+2])
        for r in rr[s]:
            q=r.next
            a,b=edges.get((r,1)),edges.get((q,0))
            if not a or not b:continue
            if s not in STAR:
                add('outside',r,q,a,b)
                continue
            if (s,q.n) in blocked:continue
            geo1,left,edge=coords[s]
            unused=(edge-geo1[r.n][4])/(edge-left)
            star=marked.get((s,q.n))
            add('star' if star else 'unmarked',r,q,a,b,unused,star)
    if save:write(OUT/(mode+'-cases.tsv'),[z.info for k in sorted(data) for z in data[k]])
    print(mode,Counter({k:len(v) for k,v in windows.items()}),Counter(x.role for group in data.values() for x in group),flush=True)
    return data,windows

def sources(ps):
    src=[]
    for t in table(HERE/'fresh18/scans.tsv'):
        s=int(t['scan'])
        if s not in SCANS:continue
        f=Path(t['local'])
        assert f==ROOT/ps[s-1]['source'] and t['yale']==ps[s-1]['yale'] and f.is_file()
        h=sha256()
        with f.open('rb') as stream:
            for chunk in iter(lambda:stream.read(1<<20),b''):h.update(chunk)
        assert h.hexdigest()==t['sha256']
        src.append({k:t[k] for k in ('scan','folio','leaf','local','yale','institution','retrieved','sha256')})
    assert {int(t['scan']) for t in src}==SCANS
    write(OUT/'sources.tsv',src)

if __name__=='__main__':
    ps=edition()
    rr=rows(ps)
    geo=mark(rr)
    for mode in ('px','book'):extract(ps,rr,geo,mode)
    sources(ps)

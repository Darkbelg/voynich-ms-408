"""Edition 20 groups. Read frozen alignment without publishing into any earlier study."""
from hashlib import sha256
from itertools import groupby, pairwise
from statistics import median
from dataclasses import dataclass
from ..model import book, rows, HERE, table, write
from ..twosides19.base import STAR, HELD, leaf, box, ids
from ..distances.find import full, gap

OUT=HERE/'edges21'
SHA='2cad92b4ed069fd506283146817f22637a1ed5b2b44203f748e47a48ce379f3b'

def edition():
    if sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()==SHA:return book()
    from ..carry.previous import pages
    return pages('edition20')

def markers():
    cut=set()
    marked={}
    for t in table(HERE/'twosides19/alignment.tsv'):
        s=int(t['scan'])
        if t['retained']=='1':
            marked[s,int(t['target'])]=t
        if not t['target']:
            for key in ('a_first','a_three','a_parts','b_first','b_three','b_parts'):
                for n in t[key].split()[::2]:cut.add((s,int(n)))
    assert not cut.intersection(marked) and len(marked)==192
    return marked,cut

@dataclass
class Case:
    s:int
    role:str
    a:tuple
    b:tuple
    left:tuple
    info:dict

def cases(ps,rr,rule):
    marked,cut=markers()
    for s in sorted(STAR):
        p=ps[s-1]
        lines=[r for r in rr[s] if r.kind=='line']
        starts=[min(x.box[0] for x in r.sites) for r in lines]
        ends=sorted(max(x.box[2] for x in r.sites) for r in lines)
        edge=ends[(9*len(ends)-1)//10]
        def good(r):
            return r is not None and r.kind=='line' and not r.bad and not r.unsure and r.n not in p.get('detachedRows',[])
        def build(u):
            d=[0]+[gap(a,b) for a,b in pairwise(u)]+[0]
            cuts=[0]+[j for j in range(1,len(u)) if (p['evidence'][u[j-1].idx][0]=='space' if rule=='book' else d[j]>=15)]+[len(u)]
            for i,j in pairwise(cuts):
                v=u[i:j]
                yield v if 1<=len(v)<=8 and all(x.codes for x in v) and all(-25<=x<=150 for x in d[i:j+1]) else None
        def add(role,r,q,left,a,b):
            star=marked.get((s,q.n),{}) if r!=q else {}
            room=edge-max(x.box[2] for x in left)
            blank=(edge-max(x.box[2] for x in r.sites))/(edge-median(starts))
            info=dict(rule=rule,scan=s,leaf=leaf(s),folio=p['label'],role=role,row=r.n,next=q.n,
                      prev=left[-1].ink,first=a[0].ink,cut=a[-1].ink,start=b[0].ink,last=b[-1].ink,
                      boxA=box(a),boxB=box(b),n=len(a),m=len(b),inks=ids(x.ink for x in a+b),
                      open=sum(p['evidence'][x.idx][1]=='open' for x in a[:-1]+b[:-1]),
                      room=room,edge=edge,blank=round(blank,5),star_x=star.get('x',''),star_y=star.get('y',''))
            return Case(s,role,tuple(map(full,a)),tuple(map(full,b)),tuple(full(x) if x.codes else '?' for x in left),info)
        edges={}
        for r in lines:
            if not good(r):continue
            for _,members in groupby(r.sites,key=lambda x:x.seg):
                u=list(members)
                g=list(build(u))
                if len(g)<2:continue
                if u[0] is r.sites[0] and g[0]:edges[r,0]=g[0]
                if u[-1] is r.sites[-1] and g[-1]:edges[r,1]=u[:-len(g[-1])],g[-1]
                for i in range(1,len(g)-2):
                    if g[i] and g[i+1]:
                        left=u[:u.index(g[i][0])]
                        yield add('inside',r,r,left,g[i],g[i+1])
        for r in lines:
            q=r.next
            if (r,1) not in edges or (q,0) not in edges or (s,q.n) in cut:continue
            left,a=edges[r,1]
            yield add('star' if (s,q.n) in marked else 'ordinary',r,q,left,a,edges[q,0])


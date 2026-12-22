from ..model import HERE,book,rows,table,write,RESERVE,PARTS,fold
from ..switch14.predict import leaf
from ..distances.find import full,gap,ROOT
from ..hidden.predict import box
from itertools import groupby,pairwise
from hashlib import sha256
from collections import defaultdict, Counter
from statistics import mean,median
OUT=HERE/'carry17'
SHA='939103ddce9c26e8d4ac1c01b12daf379e07982964edc9e6bc63dc3271a236e2'
BAN=PARTS|{129,130}
NEW={15,18,55}
HELD={leaf(s) for s in RESERVE}
def edition():
    if sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()==SHA:return book()
    from ..carry.previous import pages
    return pages('edition16')
def panel(s):
    if leaf(s) in HELD:return 0
    return fold(leaf(s))
def text(z):return ' '.join(z)
def bounds(u):return max(a.box[2] for a in u)-min(a.box[0] for a in u)
def eligible(r,p):
    return r.kind=='line' and not r.bad and not r.unsure and r.n not in p.get('detachedRows',[]) and len({a.seg for a in r.sites})==1
def extract(ps,mode):
    out=[]
    openings=[]
    for s,rr in rows(ps).items():
        if s in BAN or not 3<=s<=206:continue
        p=ps[s-1]
        prev=active=None
        def end(r):return p['evidence'][r.sites[-1].idx][0]=='stop'
        for r in rr:
            starts=r.n==1 or (prev and prev.next is r and end(prev))
            if not prev or prev.next is not r or end(prev):active=None
            prev=r
            if not eligible(r,p):
                active=None
                continue
            u=r.sites
            w=tuple(full(a) if a.codes else None for a in u)
            d=[999]+[gap(a,b) for a,b in pairwise(u)]
            cuts=[i for i in range(1,len(u)) if (p['evidence'][u[i-1].idx][0]=='space' if mode=='book' else d[i]>=15)]
            if cuts and cuts[0]<=10 and all(w[:cuts[0]]):
                j=cuts[0]
                opening=dict(scan=s,row=r.n,start=int(bool(starts)),first=u[0].ink,last=u[j-1].ink,word=text(w[:j]),box=box(u[:j]),gap=d[j])
                openings.append(opening)
            else:opening=None
            for i,j in pairwise(cuts):
                if not 2<=j-i<=7 or not all(w[i-1:j+1]) or not all(-25<=v<=150 for v in d[i:j+1]):continue
                out.append(dict(mode=mode,scan=s,folio=p['label'],band=panel(s),row=r.n,head=active['row'] if active else 0,
                    first=u[i].ink,last=u[j-1].ink,left=w[i-1],right=w[j],word=text(w[i:j]),length=j-i,
                    width=bounds(u[i:j]),box=box(u[i:j]),inks=' '.join(str(a.ink) for a in u[i:j]),
                    gaps=' '.join(map(str,d[i:j+1])),open=int(any(p['evidence'][a.idx][1]=='open' for a in u[i:j-1]))))
            if starts:active=opening
    return openings,out
if __name__=='__main__':
    ps=edition()
    for mode in ('book','px'):
        op,g=extract(ps,mode)
        write(OUT/(mode+'-heads.tsv'),op)
        write(OUT/(mode+'-groups.tsv'),g)
        print(mode,len(op),len(g),sum(bool(t['head']) for t in g),Counter(t['band'] for t in g if t['head']))

from ..model import HERE,book,rows,table,write,RESERVE,PARTS,fold
from ..switch14.predict import leaf
from ..distances.find import full,gap,ROOT
from ..hidden.predict import box
from itertools import groupby,pairwise
from hashlib import sha256
from collections import defaultdict, Counter
from statistics import mean,median
OUT=HERE/'slot16'
SHA='bedd8e317e097f00df8dfe046aa95c1e11b52178ef5792814b53e7e57b46ac78'
BAN=PARTS|{129,130}
NEW={15,18,55}
FREE={int(t['first']) for t in table(HERE/'unused16/targets.tsv')}
HELD={leaf(s) for s in RESERVE|NEW}
def edition():
    if sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()==SHA:return book()
    from ..carry.previous import pages
    return pages('edition15')
def panel(s):
    if s in NEW:return 7
    if s in RESERVE:return 0
    if leaf(s) in HELD:return -1
    return fold(leaf(s))
def dataset(ps):
    for s,rr in rows(ps).items():
        if s in BAN or not 3<=s<=206 or panel(s)<0:continue
        p=ps[s-1]
        for r in rr:
            if r.kind!='line' or r.bad or r.unsure or r.n in p.get('detachedRows',[]):continue
            for _,seg in groupby(r.sites,key=lambda a:a.seg):
                u=list(seg)
                if len(u)<3 or (panel(s)==7 and u[0].ink not in FREE):continue
                yield r,u,tuple(full(a) if a.codes else None for a in u),[999]+[gap(a,b) for a,b in pairwise(u)],['']+[p['evidence'][a.idx][0] for a in u[:-1]]
def fit(s,f):
    return panel(s) in range(1,7) and panel(s)!=f
def groups(u,w,d,dec,k):
    cuts=[i for i in range(1,len(u)) if (dec[i]=='space' if k=='book' else d[i]>=k)]
    for a,b in pairwise(cuts):
        if all(w[a-1:b+1]) and all(-25<=v<=150 for v in d[a:b+1]):
            yield a,b
def sign(x):
    return (x>0)-(x<0)

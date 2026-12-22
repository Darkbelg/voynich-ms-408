from ..model import HERE,book,rows,table,write,RESERVE,PARTS,fold
from ..switch14.predict import leaf
from ..distances.find import full,gap,ROOT
from ..hidden.predict import box
from itertools import groupby,pairwise
from hashlib import sha256
from collections import defaultdict, Counter
from statistics import mean,median
OUT=HERE/'link20'
SHA='b2c801bb05639321e98ce0b0d21edce68993b82b2ccd566ff0a96055728b08a0'
BAN=PARTS|{129,130}
NEW={15,18,55}
HELD={leaf(s) for s in RESERVE}
def edition():
    if sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()==SHA:return book()
    from ..carry.previous import pages
    return pages('edition19')
def panel(s):
    if leaf(s) in HELD:return 0
    return fold(leaf(s))
def text(z):return ' '.join(z)
def bounds(u):return max(a.box[2] for a in u)-min(a.box[0] for a in u)
def eligible(r,p):
    return r.kind=='line' and not r.bad and not r.unsure and r.n not in p.get('detachedRows',[])
def code(a):
    if not a.codes:return '?' if full(a)=='?' else '!'
    return 'G3' if full(a) in ('G3a','G3b','G3u') else full(a)
def segments(ps):
    for s,rr in rows(ps).items():
        if s in BAN or not 3<=s<=206:continue
        for r in rr:
            if eligible(r,ps[s-1]):
                for _,members in groupby(r.sites,key=lambda a:a.seg):
                    u=list(members)
                    yield r,u,tuple(map(code,u))

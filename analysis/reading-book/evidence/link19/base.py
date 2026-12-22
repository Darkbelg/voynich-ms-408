from ..model import HERE,book,rows,table,write,RESERVE,PARTS,fold
from ..switch14.predict import leaf
from ..distances.find import full,gap,ROOT
from ..hidden.predict import box
from itertools import groupby,pairwise
from hashlib import sha256
from collections import defaultdict, Counter
from statistics import mean,median
OUT=HERE/'link19'
SHA='bcf2100f8ecfa389523ce62b5de5da4604e815209c734d3d4f357ea1a2bd173d'
BAN=PARTS|{129,130}
NEW={15,18,55}
HELD={leaf(s) for s in RESERVE}
def edition():
    if sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()==SHA:return book()
    from ..carry.previous import pages
    return pages('edition18')
def panel(s):
    if leaf(s) in HELD:return 0
    return fold(leaf(s))
def text(z):return ' '.join(z)
def bounds(u):return max(a.box[2] for a in u)-min(a.box[0] for a in u)
def eligible(r,p):
    return r.kind=='line' and not r.bad and not r.unsure and r.n not in p.get('detachedRows',[])

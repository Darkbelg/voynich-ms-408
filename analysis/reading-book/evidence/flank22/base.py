from ..twosides19.base import ROOT,HERE,table,book,rows,write,band,leaf,STAR,SCANS,full,gap,box
from ..chain20.test import align
from collections import Counter,defaultdict
from hashlib import sha256
from itertools import groupby,pairwise
from statistics import median,mean
SHA='0f6d7fbe188cee9e8c68b8953b625957931d8930eb96f07e80afb2e4f09f7b84'
OUT=HERE/'flank22'
def edition():
    if sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()==SHA:return book()
    from ..carry.previous import pages
    return pages('edition21')
TARGET=tuple('G'+str(z) for z in [1,87,3,296,296,64,75])
def fragments(ps):
    for s,rr in rows(ps).items():
        if s not in SCANS: continue
        p=ps[s-1]
        for r in rr:
            if r.kind!='line' or r.bad or r.unsure or r.n in p.get('detachedRows',[]):continue
            for _,items in groupby(r.sites,key=lambda a:a.seg):
                u=list(items)
                yield s,r,u,tuple(full(t) if t.codes else '?' for t in u)

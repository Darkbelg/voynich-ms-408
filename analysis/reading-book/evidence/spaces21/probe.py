"""Reproduce the edition 20 turn sample from the reading book."""
from collections import defaultdict
from hashlib import sha256
from itertools import groupby, pairwise
from pathlib import Path
import sys

OUT = Path(__file__).resolve().parent
sys.path.insert(0,str(OUT.parents[1]))
from evidence.model import book, rows, PARTS, table, write

DIGEST = '2cad92b4ed069fd506283146817f22637a1ed5b2b44203f748e47a48ce379f3b'
SOURCES = {int(x['scan']):x for x in table(OUT.parent/'fresh18/scans.tsv')}

def leaf(s):
    return int(SOURCES[s]['leaf'])

def gap(a,b):
    return b.box[0]-a.box[2]

def body(p,r):
    return r and r.kind=='line' and not r.bad and not r.unsure and r.n not in p.get('detachedRows',[])

def sig(v):
    return tuple(a.val for a in v)

if sha256((OUT.parents[1]/'readings.js').read_bytes()).hexdigest()==DIGEST:
    ps=book()
else:
    from evidence.carry.previous import pages
    ps=pages('edition20')

segments=[]
turns=[]
labels=[]
for s,rr in rows(ps).items():
    if not 3<=s<=206:
        continue
    p=ps[s-1]
    for r in rr:
        for a in r.sites:
            a.s=s
            a.n=r.n
            a.val='+'.join(m[2] or m[1] for m in a.ms) if a.codes else ''
            a.cut,a.grade,_=p['evidence'][a.idx]
        if r.kind=='label' and all(sig(r.sites)):
            labels.append(r.sites)
        if s in PARTS|{129,130} or not body(p,r):
            continue
        chunks=[list(g) for _,g in groupby(r.sites,key=lambda a:a.seg)]
        segments.extend(chunks)
        if not r.end and body(p,r.next):
            first=next(groupby(r.next.sites,key=lambda a:a.seg))[1]
            turns.append((chunks[-1],list(first)))

def groups(v,t):
    b=[i for i in range(1,len(v)) if t<=gap(v[i-1],v[i])<=150]
    for l,r in pairwise(b):
        g=v[l:r]
        if all(sig(g)) and all(-25<=gap(a,b)<t for a,b in pairwise(g)):
            yield g

def edge(v,t,left):
    for i in (range(len(v)-1,0,-1) if left else range(1,len(v))):
        a,b=v[i-1],v[i]
        if not (b if left else a).val:
            return []
        if t<=gap(a,b)<=150:
            return v[i:] if left else v[:i]
        if not -25<=gap(a,b)<t:
            return []
    return []

def parts(t):
    gs=defaultdict(list)
    for seg in segments:
        for g in groups(seg,t):
            gs[sig(g)].append(g)
    ts=[]
    for l,r in turns:
        a,b=edge(l,t,True),edge(r,t,False)
        if a and b:
            ts.append((a,b))
    return gs,ts

def valid(u):
    return len(u)==3 and all(sig(u)) and all(-25<=gap(a,b)<=150 for a,b in pairwise(u))

six=defaultdict(list)
for u in segments:
    for i in range(len(u)-5):
        w=u[i:i+6]
        if valid(w[:3]) and valid(w[3:]) and -25<=gap(w[2],w[3])<=150:
            six[sig(w)].append(w)
sixturn=[(l[-3:],r[:3]) for l,r in turns if valid(l[-3:]) and valid(r[:3])]

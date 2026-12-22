"""Prediction from an interval at fixed history on the same scan."""
from .find import *
from ..model import fold
from math import log2
from statistics import mean
from random import Random
def events(ps,depth):
    z=[]
    for _,s,p,r in valid(ps):
        ls=r.sites
        for i in range(2,len(ls)-2-depth):
            a,b=ls[i:i+2]
            target=ls[i+2+depth]
            if target.seg!=ls[i-2].seg:continue
            chunk=ls[i-2:i+3+depth]
            if not all(t.codes for t in chunk):continue
            d=gap(a,b)
            if not (-25<=d<=6 or 20<=d<=150):continue
            interior=0<i-2 and i+3+depth<len(ls) and ls[i-3].seg==ls[i+3+depth].seg and r.n>1
            z.append((s,fold(s),int(d>=20),interior,tuple(t.codes for t in chunk[:-1]),target.codes,a.ink,target.ink))
    return z
def test(z,n,depth):
    allcounts=Counter()
    bands=Counter()
    strata=defaultdict(list)
    for s,f,w,keep,h,y,a,b in z:
        k=h[3-n:]
        if f:
            allcounts[k,w,y]+=1
            bands[f,k,w,y]+=1
        strata[s,f,k].append((w,keep,y,a,b))
    for (s,f,k),lst in strata.items():
        def score(t):
            v=t[2]
            return log2((allcounts[k,1,v]-bands[f,k,1,v]+0.5)/(allcounts[k,0,v]-bands[f,k,0,v]+0.5))
        for l in lst:
            if l[0]:continue
            for r in lst:
                if not r[0]:continue
                d=score(r)-score(l)
                yield dict(sample='dev' if f else 'reserve',scan=s,history=n,skip=depth,inside=int(r[1] and l[1]),
                    close=l[3],wide=r[3],ctarget=l[4],wtarget=r[4],same=int(l[2]==r[2]),
                    win=(1 if d>0 else 0 if d<0 else 0.5),gain=1-log2(1+2**-d))
def main():
    ps=book()
    totals=[]
    for depth in (0,1,2,3):
        z=events(ps,depth)
        for n in (1,3):
            pairs=list(test(z,n,depth))
            if n==3:write(OUT/('history'+str(depth)+'.tsv'),pairs)
            for inside in (0,1):
                for sample in ['dev','reserve']:
                    rows=[t for t in pairs if t['sample']==sample and t['inside']>=inside]
                    if not rows:continue
                    scans=defaultdict(list)
                    for t in rows:scans[t['scan']].append(t)
                    wins=[mean(t['win'] for t in a) for a in scans.values()]
                    gains=[mean(t['gain'] for t in a) for a in scans.values()]
                    rng=Random(408)
                    bounds=sorted(sum(rng.choices(wins,k=len(wins)))/len(wins) for _ in range(2000))
                    totals.append(dict(skip=depth,history=n,inside=inside,sample=sample,pairs=len(rows),scans=len(scans),
                        identical=sum(t['same'] for t in rows),ties=sum(t['win']==0.5 for t in rows),win=round(mean(wins),4),
                        low=round(bounds[49],4),high=round(bounds[1949],4),bits=round(mean(gains),4)))
    write(OUT/'forward.tsv',totals)
if __name__=='__main__':main()

"""Exploratory comparison around the double descending loop at 196006037."""
from .test import *
from ..model import PARTS
from itertools import pairwise
def main():
    ps=edition()
    out=[]
    for s,rr in rows(ps).items():
        if s in PARTS|{129,130}:continue
        for r in rr:
            if r.kind!='line' or r.bad or r.unsure: continue
            for i in range(3,len(r.sites)-2):
                g=r.sites[i-3:i+3]
                if len(set(a.seg for a in g))>1 or not all(a.codes for a in g):continue
                if full(g[2])!='G54' or full(g[3])!='G3':continue
                a,b,c,d,e=map(lambda t:gap(*t),pairwise(g))
                out.append(dict(scan=s,row=r.n,ink=g[2].ink,first=g[0].ink,last=g[-1].ink,box=box(g),forms=' '.join(map(full,g)),
                    ring=int(full(g[0])=='G87'),double=int(full(g[1])=='G54'),left=a,between=b,right=c,next=d,outer=e,
                    marks=' '.join(ps[s-1]['evidence'][u.idx][0] for u in g[:-1])))
    write(OUT/'double.tsv',out)
    for scan in ('all','stars','matching'):
        z=[t for t in out if t['double'] and (scan=='all' or scan=='stars' and t['scan']>=183 or scan=='matching' and t['ring'])]
        print(scan,len(z),Counter(k for t in z for k in ('left','between','right') if t[k]>=15),Counter(t['marks'].split()[1]+' '+t['marks'].split()[2] for t in z))
        print([(t['ink'],t['between'],t['right']) for t in z if t['right']>=15])
if __name__=='__main__':main()

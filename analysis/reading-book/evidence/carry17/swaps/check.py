"""Assignment exchange. Run from anywhere with Python 3.10+."""
import sys, hashlib
from pathlib import Path
from collections import Counter, defaultdict
from statistics import mean
from itertools import pairwise, combinations
from functools import lru_cache

OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(OUT.parents[2]))
from evidence.model import book, rows, HERE, BANDS, PARTS, RESERVE, table, write
from evidence.distances.find import full, gap, ROOT
from evidence.switch14.predict import leaf

def edition():
    if hashlib.sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()=='939103ddce9c26e8d4ac1c01b12daf379e07982964edc9e6bc63dc3271a236e2':
        return book()
    from evidence.carry.previous import pages
    return pages('edition16')

def box(v):
    return tuple(op(a.box[j] for a in v) for j,op in enumerate((min,min,max,max)))

def fields(v,p,key):
    return {key+'_'+k:q for k,q in dict(
        first=v[0].ink,last=v[-1].ink,box=' '.join(map(str,box(v))),
        sites=' '.join(str(a.ink) for a in v),forms=' '.join(map(full,v)),
        open_count=sum(p['evidence'][a.idx][1]=='open' for a in v[:-1])).items()}

def extract(ps,rs,mode):
    for s,rr in rs.items():
        if s in PARTS|{129,130} or not 3<=s<=206:continue
        p=ps[s-1]
        marks=p['evidence']
        band=next(i for i,(l,h) in enumerate(BANDS,1) if l<=s<=h)
        prev=head=None
        laststop=False
        for r in rr:
            u=r.sites
            start=r.n==1 or (prev and prev.next is r and laststop)
            if not prev or prev.next is not r or start:head=None
            prev=r
            laststop=marks[u[-1].idx][0]=='stop'
            if (r.kind!='line' or r.bad or r.unsure or r.n in p.get('detachedRows',[])
                or len({a.seg for a in u})!=1 or any(marks[a.idx][0]=='stop' for a in u[:-1])):
                head=None
                continue
            d=[None]+[gap(a,b) for a,b in pairwise(u)]
            cuts=[i for i in range(1,len(u)) if (marks[u[i-1].idx][0]=='space' if mode=='book' else d[i]>=15)]
            if start:
                if cuts and 1<=cuts[0]<=10 and all(a.codes for a in u[:cuts[0]]):
                    head=u[:cuts[0]]
                    startrow=r.n
                continue
            if not head:continue
            for i,j in pairwise(cuts):
                if not 2<=j-i<=7 or not all(a.codes for a in u[i-1:j+1]):continue
                if any(not -25<=g<=150 for g in d[i:j+1]):continue
                target=u[i:j]
                x,_,right,_=box(target)
                yield dict(mode=mode,scan=s,folio=p['label'],band=band,reserve=int(s in RESERVE),
                    startrow=startrow,row=r.n,length=j-i,width=right-x,
                    left=full(u[i-1]),right=full(u[j]),left_ink=u[i-1].ink,right_ink=u[j].ink,
                    gaps=' '.join(map(str,d[i:j+1])),**fields(head,p,'head'),**fields(target,p,'target'),
                    local=str(ROOT/p['source']),yale=p['yale'])

def main():
    ps=edition()
    rs=rows(ps)
    records=[]
    for mode in ('book','15'):
        a=list(extract(ps,rs,mode))
        print(mode,len(a),len(set(t['head_first'] for t in a)),Counter(t['band'] for t in a))
        records.extend(a)
    write(OUT/'targets.tsv',records)

if __name__=='__main__':main()

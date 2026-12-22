"""Which of several familiar cuts separates two groups on a new page?"""
from .model import *
from math import prod
from collections import defaultdict

def pairs(rr):
    for row in rr:
        if row.kind!='line' or row.bad:continue
        cuts=[]
        for i,(a,b,role,l,r) in enumerate(row.contexts()):
            if role!='line' or not -25<=distance(a,b,role)<=150:
                cuts=[]
                continue
            if distance(a,b,role)<20:continue
            cuts.append(i+1)
            if len(cuts)>=2:
                yield row,cuts[-3:]

def form(sites,variant):
    if not all(m.codes for m in sites):return None
    return tuple(tuple(m[2] or m[1] for m in a.ms) if variant else a.codes for a in sites)

def test(rs,f,model,variant):
    counts=Counter()
    for s,rr in rs.items():
        if s in PARTS|RESERVE or fold(s)==f or (not f and s in (129,130)):continue
        for row,cuts in pairs(rr):
            a,b=cuts[-2:]
            pattern=form(row.sites[a:b],variant)
            if pattern:counts[pattern]+=1
    for s,rr in rs.items():
        if s in PARTS or fold(s)!=f:continue
        for row,cuts in pairs(rr):
            if len(cuts)<3:continue
            x,y,z=cuts
            sites=row.sites[x:z]
            seq=form(sites,variant)
            if not seq or min(y-x,z-y)<2:continue
            opts=[]
            for j in range(2,len(seq)-1):
                ca,cb=counts[seq[:j]],counts[seq[j:]]
                if not ca or not cb:continue
                ctx,pair,_,label,_=model.score(sites[:j],sites[j:])
                opts.append((j,-abs(len(seq)-2*j),ca*cb,label,pair,ctx))
            if len(opts)<2 or not any(a[0]==y-x for a in opts):continue
            t=dict(scan=s,row=row.n,first=sites[0].ink,ink=sites[y-x-1].ink,last=sites[-1].ink,
                   length=len(seq),positions=','.join(str(a[0]) for a in opts),target=y-x)
            for i,k in enumerate(['midpoint','product','edge','pair','context'],1):
                best=max(a[i] for a in opts)
                winners=[a[0] for a in opts if a[i]==best]
                t[k]=round(1/len(winners),5) if y-x in winners else 0
            yield t

if __name__=='__main__':
    rs=rows(book())
    out=[]
    for f,m in fits(rs,[1,2,3,4,5,6,0]):
        for variant in (False,True):
            cases=list(test(rs,f,m,variant))
            if cases and f==0:write(HERE/('split-variants.tsv' if variant else 'split-sites.tsv'),cases)
            out.append(dict(fold=f,variants=int(variant),sites=len(cases),pages=len(set(t['scan'] for t in cases)),
                        **{k:round(sum(t[k] for t in cases),3) for k in ['midpoint','product','edge','pair','context']}))
    write(HERE/'split.tsv',out)

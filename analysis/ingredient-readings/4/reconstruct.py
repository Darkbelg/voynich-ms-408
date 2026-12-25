from pathlib import Path
import sys
h=Path(__file__).resolve().parent
sys.path.insert(0,str(h.parent))
from common import *
anchors={196017006:'17',196042021:'42'}
out=[];sites=[];edges=[]
for mode in ('index','trial'):
    allg=list(lines(mode))
    q={anchors[g[0].ink]:u[i:i+3] for s,u in allg for i,g in enumerate(u) if g[0].ink in anchors}
    for r,(x,y,z) in q.items():
        assert y[0].ink in (196017009,196042026) and z[0].ink in (196017012,196042029)
        variants={'book':sig(y)}
        if r=='42':
            variants.update(one=sig(y)[:2]+('G13.1',),loose=sig(y)[:2]+('G296','G8','G8','G9a'))
        for v,mid in variants.items():
            samples={k:collections.defaultdict(set) for k in ('both','middle','first') if v=='book' or k!='first'}
            ns=collections.Counter()
            for s,u in allg:
                if sheet(s) in {sheet(196),sheet(125)}:continue
                for i,(b,d) in enumerate(zip(u,u[1:])):
                    a0=u[i-1] if i else []
                    if not clear(b) or not clear(d):continue
                    lhs=clear(a0) and sig(a0)==sig(x)
                    rhs=sig(b)==mid
                    for k,ok in [('middle',rhs),('both',lhs and rhs),('first',lhs)]:
                        if k not in samples or not ok:continue
                        samples[k][sig(d)].add(sheet(s));ns[k]+=1
                        sites.append([mode,r,v,k,s,sheet(s),label(d),c.addr(a0),c.addr(b),c.addr(d),c.boxes(d),rep(sig(d)),int(sig(d)==sig(z))])
            for k,vals in samples.items():
                best=max(map(len,vals.values()),default=0)
                tops=sorted(rep(j) for j,n in vals.items() if len(n)==best)
                out.append([mode,r,v,k,ns[k],len(set().union(*vals.values())),len(vals),best,len(tops),tops[0] if len(tops)==1 else '-',rep(sig(z)),len(vals.get(sig(z),())),int(tops==[rep(sig(z))])])
    for s,u in allg:
        if s not in (66,204):continue
        for i,g in enumerate(u):
            for j,m in enumerate(g):
                if m.ink not in (66008001,66008019,204037033,204040017):continue
                end=66008005 if m.ink==66008001 else 66008022 if m.ink==66008019 else 204037037 if s==204 and m.ink==204037033 else 204040020
                right=next(k for k in range(i,len(u)) if any(o.ink==end for o in u[k]))
                l=u[i-1] if i and not j else []
                adj=u[right+1] if right+1<len(u) and u[right][-1].ink==end else []
                edges.append([mode,m.ink,c.addr(g),int(not j and right==i and g[-1].ink==end),c.addr(l),rep(sig(l)),c.addr(adj),rep(sig(adj))])
table(h/'reconstruction.tsv','division row alternative context observations sheets choices best_support tied_at_best unique_choice target target_sheets exact_win',out)
table(h/'training.tsv','division row alternative context scan sheet folio first middle next next_box continuation matches',sites)
table(h/'neighbours.tsv','division start enclosing_first_group separate left_ink left right_ink right',edges)

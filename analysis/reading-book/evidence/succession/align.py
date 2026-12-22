"""Measure sensitivity to matching stars at the edge instead of farther down the line."""
from .prepare import *
from statistics import median
from fractions import Fraction

def assign(ps):
    rr=rows(ps)
    by={}
    for s,records in rr.items():
        if not 183<=s<=205 or s in (202,203):continue
        group={}
        for r in records:
            if r.kind!='line':continue
            u=r.sites
            group[r.n]=(min(a.box[0] for a in u),mean(u[0].box[1::2]),median(mean(a.box[1::2]) for a in u[:3]))
        by[s]=group
    shifts=[]
    for t in table(ROOT/'analysis/blocks/tests/stars.tsv'):
        s,n,j=map(int,(t['scan'],t['row'],t['alternate']))
        x,y=float(t['x']),float(t['y'])
        g=by[s]
        left=median(z[0] for z in g.values())
        vals={}
        for i,k in enumerate(['first','three'],1):
            (d,a),(e,b)=sorted((abs(y-z[i]),r) for r,z in g.items() if x-50<=z[0]<=left+300)[:2]
            vals.update({k:a if d<=55 else 0,k+'_d':d,k+'_extra':e-d,k+'_other':b})
        shifts.append(dict(**t,**vals))
    write(OUT/'alignment.tsv',shifts)
    return shifts

def main():
    ps=edition()
    shifts=assign(ps)
    raw=list(table(HERE/'direct15/turns.tsv'))
    result=[]
    for criterion in ('record','first','three','stable','strict'):
        cut=set()
        for t in shifts:
            s,n=map(int,(t['scan'],t['row']))
            if not n:continue
            for k in ('first','three'):
                if criterion not in (k,'stable','strict'):continue
                if n!=t[k] or criterion=='strict' and t[k+'_extra']<=15:
                    cut.update([(s,n),(s,t[k]),(s,t[k+'_other'])])
        keep=[t for t in raw if t['clear']=='1' and t['published'] and (int(t['scan']),int(t['row'])) not in cut]
        if criterion=='stable':write(OUT/'stable.tsv',keep)
        keys={(int(t['scan']),int(t['row'])) for t in keep}
        for how in ('all','full'):
            pairs=[p for p in table(HERE/'direct15/pairs.tsv') if abs(int(p['prior']))<=5 and
                   (how=='all' or p['short']==p['other_short']=='0') and all((int(p['scan']),int(p[k])) in keys for k in ('star','control'))]
            for f in ('loop','current','prior','G7','G9'):
                vals=defaultdict(list)
                for p in pairs:
                    x=Fraction(p[f])
                    vals[p['scan'],p['star']].append(1 if x>0 else .5 if x==0 else 0)
                result.append(dict(criterion=criterion,scope=how,method=f,eligible=len(keep),
                    marked=sum(t['star']=='1' for t in keep),pairs=len(pairs),stars=len(vals),score=round(mean(map(mean,vals.values())),5)))
    write(OUT/'stable-scores.tsv',result)
    for ink in (198030050,198031019,80009013,183039031,192010031):
        a=next(a for r in rows([ps[ink//1000000-1]])[ink//1000000] for a in r.sites if a.ink==ink)
        print(ink,ps[ink//1000000-1]['evidence'][a.idx])
if __name__=='__main__':main()

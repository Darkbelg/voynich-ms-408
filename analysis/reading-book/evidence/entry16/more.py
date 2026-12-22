"""Follow-up. Test the allocation on earlier layout entries and the star pilot."""
from test import *
from evidence.model import PARTS
from collections import defaultdict

def layout(ps):
    result=[]
    for s,rr in rows(ps).items():
        if s in PARTS|{129,130} or (s not in (202,203) and not 3<=s<=182):continue
        p=ps[s-1]
        g={r.n:r for r in rr if r.kind=='line' and not r.bad and not r.unsure
            and r.n not in p.get('detachedRows',[])}
        openings=[1]+[r.n+1 for r in rr if r.kind=='line' and r.end]
        for r,t in zip(openings,openings[1:]):
            if t-r<2 or any(k not in g for k in range(r,t)):continue
            if any(g[k].next is not g[k+1] for k in range(r,t-1)):continue
            for mode in ('book','smaller','shortstart','shortend','larger','inner','px15','px20'):
                b=Block(p,g,mode,'layout',r,t)
                if not b.valid:continue
                if any(a.seg!=x[0].seg for x in (b.a,b.b) for a in x):continue
                b.sample='pilot' if s>=202 else 'early' if s<=119 else 'later'
                b.clean=all(len({a.seg for a in g[k].sites})==1 for k in range(r,t))
                result.append(b)
    return result

def analyze(train,test):
    rows=[]
    for mode in ('book','smaller','shortstart','shortend','larger','inner','px15','px20'):
        pool=[b for b in train+test if b.mode==mode]
        z=list(scores(pool,'layout'))
        rows.extend(z)
    write(OUT/'layout-pairs.tsv',rows)
    summary=[]
    for sample in ['early','later','pilot','outside']:
        select=[t for t in rows if t['sample']==sample or sample=='outside' and t['sample']!='pilot']
        anchor={(t['start'],t['other'],t['scan']) for t in select if t['mode']=='book'}
        for mode in ('book','smaller','shortstart','shortend','larger','inner','px15','px20'):
            z=[t for t in select if t['mode']==mode]
            existing={(t['start'],t['other'],t['scan']) for t in z}
            for k,sub in [('all',z),('unbroken',[t for t in z if t['clean']]),
                    ('wide',[t for t in z if t['width_difference']<=20]),
                    ('distinct',[t for t in z if t['distinct']]),
                    ('independent',list(independent(z))),
                    ('same',[t for t in z if (t['start'],t['other'],t['scan']) in anchor]),
                    ('same_book',[t for t in select if t['mode']=='book' and (t['start'],t['other'],t['scan']) in existing])]:
                summary.extend(calc(dict(sample=sample,mode=mode,subset=k),sub))
    write(OUT/'layout-scores.tsv',summary)

def main():
    ps=source()
    development=collect(ps)
    test=layout(ps)
    print(Counter((a.mode,a.sample) for a in test))
    write(OUT/'layout.tsv',[dict(b.desc(),clean=int(b.clean)) for b in test])
    analyze(development,test)
if __name__=='__main__':main()

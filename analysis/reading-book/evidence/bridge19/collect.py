"""Physical sites from the frozen reading book. Do not select by divisions."""
from ..restart18.base import (HERE, book, rows, eligible, BAN, panel, groupby, full, gap,
                             box, write, table, pairwise, sha256, ROOT)
from ..restart18.swap import A, B

OUT=HERE/'bridge19'
SHA='bcf2100f8ecfa389523ce62b5de5da4604e815209c734d3d4f357ea1a2bd173d'

def edition():
    if sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()==SHA:return book()
    from ..carry.previous import pages
    return pages('edition18')

def cases(ps):
    tips={t["ink"]:t["sample"] for t in table(ROOT/"analysis/grounding/left-loop/sites.tsv")}
    old={(int(t['scan']),int(t['row'])):t for t in table(HERE/'fresh18/rows.tsv')}
    recent={(int(t['scan']),int(t['row'])) for t in table(HERE/'restart18/areas.tsv')}
    for s,rr in rows(ps).items():
        if s in BAN or not 3<=s<=206:continue
        p=ps[s-1]
        for r in rr:
            if not eligible(r,p):continue
            for seg,u in groupby(r.sites,key=lambda a:a.seg):
                u=list(u)
                w=[full(a) if a.codes else '?' for a in u]
                d=['']+[gap(a,b) for a,b in pairwise(u)]+['']
                for i in range(len(u)-1):
                    if w[i:i+2]!=A[:2]:continue
                    o=old[s,r.n]
                    flagged=sum(int(o[k]) for k in ('narrative','packet','review','direct','crop'))
                    t=dict(scan=s,folio=p['label'],band=panel(s),row=r.n,seg=seg,bar=u[i].ink,
                           flagged=int(flagged>0),restart=int((s,r.n) in recent),mask=o['mask'],buffer=o['buffer'],adjacent=o['adjacent'],
                           priorReview=int(any(str(a.idx) in p.get('priorTrial',{}) for a in r.sites)),
                           local=str(ROOT/p['source']),yale=p['yale'])
                    for j in range(-4,7):
                        n=i+j
                        a=u[n] if 0<=n<len(u) else None
                        t['f'+str(j)]=w[n] if a else ''
                        t['ink'+str(j)]=a.ink if a else ''
                        t['d'+str(j)]=d[n] if a else ''
                        t['box'+str(j)]=box([a]) if a else ''
                    for j in ('-1','-2','-3'):
                        t['tipSource'+j]=tips.get(str(t['ink'+j]),'')
                    t['long']=int(i>=2 and w[i-2]=='G87' and u[i-1].codes==(3,))
                    t['forward']=int(w[i:i+5]==A+B)
                    t['reverse']=int(i>=2 and w[i-2:i+3]==B+A)
                    yield t
if __name__=='__main__':
    data=list(cases(edition()))
    write(OUT/'cases.tsv',data)
    print(len(data),"barred pair and ring instances")

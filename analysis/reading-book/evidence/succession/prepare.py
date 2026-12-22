from ..hidden.predict import valid,box,form
from ..model import rows,table,write,book,HERE,RESERVE,PARTS
from ..distances.find import gap,full,ROOT
from collections import Counter,defaultdict
from hashlib import sha256
from itertools import groupby
from statistics import mean
OUT=HERE/'succession'
SHA='d1cd1a2a4566e4d85c7984a03683cba72d660d5c673a70a4b73440833cce4193'
def edition():
    if sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()==SHA:return book()
    from ..carry.previous import pages
    return pages('edition14')
def prepare(names,basename):
    ps=edition()
    lookup={a.ink:(r,i) for s,rr in rows(ps).items() for r in rr for i,a in enumerate(r.sites)}
    old={(int(t['scan']),int(t['row'])):t['status'] for t in table(HERE/'newfold/rows.tsv')}
    for path in ('hidden/observations','cupnumber/observations','flanks/observations','progression/observations'):
        if (HERE/(path+'.tsv')).exists():
            for t in table(HERE/(path+'.tsv')):
                old[int(t['scan']),int(t['row'])]=path.split('/')[0]
    allsites=[]
    for name,pairs in names.items():
        areas=[]
        for j,(a,b) in enumerate(pairs,1):
            r,l=lookup[a]
            rr,h=lookup[b]
            assert rr is r
            u=r.sites[l:h+1]
            z=dict(area=name+str(j),photo=str(ROOT/ps[r.s-1]['source']),rectangle=box(u))
            areas.append(z)
            allsites.append(dict(**z,scan=r.s,row=r.n,kind=r.kind,first=a,last=b,exposure=old.get((r.s,r.n),'unchecked'),inks=' '.join(str(t.ink) for t in u)))
        (OUT/name).mkdir(exist_ok=True)
        write(OUT/name/'areas.tsv',areas)
    write(OUT/(basename+'.tsv'),allsites)

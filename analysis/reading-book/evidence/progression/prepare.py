from ..hidden.predict import valid,box,form
from ..model import rows,table,write,book,HERE,RESERVE,PARTS
from ..distances.find import gap,full,ROOT
from collections import Counter,defaultdict
from hashlib import sha256
from itertools import groupby
from statistics import mean
OUT=HERE/'progression'
SHA='55fb913b489712e6956bf0d9dd111ae6d41eb34f20a102d0d8e730153b3658dd'
def edition():
    if sha256((HERE.parent/'readings.js').read_bytes()).hexdigest()==SHA:return book()
    from ..carry.previous import pages
    return pages('edition13')
A={'beech':[(67030001,67030010),(69008001,69008012)],'hazel':[(76005001,76005010),(62003036,62003047)],'lemon':[(155034032,155034041),(202009007,202009020),(202010001,202010010)]}
def prepare(names,basename):
    ps=edition()
    lookup={a.ink:(r,i) for s,rr in rows(ps).items() for r in rr for i,a in enumerate(r.sites)}
    old={(int(t['scan']),int(t['row'])):t['status'] for t in table(HERE/'newfold/rows.tsv')}
    for path in ('hidden/observations','cupnumber/observations','flanks/observations'):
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
if __name__=='__main__':prepare(A,'missing')

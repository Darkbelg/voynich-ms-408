"""Exploratory opening randomization. Rotate whole opening assignments within a scan."""
from exchange import OUT,table,shared,defaultdict,mean,write
from random import Random
from statistics import stdev
from itertools import product

N=5000
def sample(mode):
    raw=[t for t in table(OUT/'targets.tsv') if t['mode']==mode]
    lookup={t['target_first']:t for t in raw}
    assert len(lookup)==len(raw)
    pages=defaultdict(list)
    for t in table(OUT/(mode+'_same.tsv')):
        if t['match']=='both':pages[int(t['scan1'])].append(t)
    rng=Random(17096)
    for scan,pairs in pages.items():
        page={t['head_first']:t['head_forms'] for t in raw if int(t['scan'])==scan}
        keys=list(page)
        h=list(page.values())
        n=len(h)
        entries=defaultdict(list)
        for t in pairs:
            a,b=(lookup[t['first'+j]] for j in ('1','2'))
            assert a['left']==b['left'] and a['right']==b['right']
            assert a['length']==b['length'] and abs(int(a['width'])-int(b['width']))<=15
            x,y=a['target_forms'],b['target_forms']
            entries[keys.index(a['head_first']),keys.index(b['head_first'])].append(
                    [shared(q,x)-shared(q,y) for q in h])
        def result(v,i,j):
            return sum((d[i]>d[j])-(d[i]<d[j]) for d in v)
        matrices=[(a,b,[[result(v,i,j) for j in range(n)] for i in range(n)]) for (a,b),v in entries.items()]
        def assignment(indices):
            return sum(z[indices[a]][indices[b]] for a,b,z in matrices)
        ids=list(range(n))
        actual=assignment(ids)
        assert actual==sum(int(t['shared']) for t in pairs)
        null=[]
        for _ in range(N):
            rng.shuffle(ids)
            null.append(assignment(ids))
        yield scan,len(pairs),actual,null

def main():
    report=[]
    for mode in ('book','15'):
        rows=list(sample(mode))
        for subset,g in [('all',rows),('ten_or_more',[q for q in rows if q[1]>=10]),
                         ('under_ten',[q for q in rows if q[1]<10]),
                         ('last_section',[q for q in rows if q[0]>=183]),
                         ('earlier',[q for q in rows if q[0]<183])]:
            for each in (0,1):
                weights=[1/n if each else 1 for s,n,a,z in g]
                denom=sum(w*n for w,(s,n,a,z) in zip(weights,g))
                def value(i):
                    return .5+.5*sum(w*(a if i is None else z[i]) for w,(s,n,a,z) in zip(weights,g))/denom
                obs=value(None)
                ref=sorted(value(i) for i in range(N))
                report.append(dict(mode=mode,subset=subset,equal='pages' if each else 'pairs',
                    scans=len(g),pairs=sum(q[1] for q in g),actual=round(obs,6),random=round(mean(ref),6),
                    low=round(ref[N//40],6),high=round(ref[N-N//40-1],6),at_least=sum(v+1e-10>=obs for v in ref)))
    write(OUT/'shuffle.tsv',report)
if __name__=='__main__':main()

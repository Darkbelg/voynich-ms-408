"""Run from this directory. Requires Python 3 and numpy."""
import csv, re, itertools, collections
from pathlib import Path
import numpy as np
rng=np.random.default_rng(20261217)
N=100000
ring=Path('order.txt').read_text().strip()
assert len(set(ring))==len(ring)==17
# Each row gives the location of each card, with row zero the observed band.
positions=np.vstack([np.arange(17),rng.random((N,17)).argsort(axis=1)]).astype('int16')
def symbols(s,variant):
    fields=re.findall(r'\[[A-Q?]+\]|[A-Q?/|]',s)
    assert ''.join(fields)==s
    for t in fields:
        if t in '/|':
            if variant!='ignore_gaps': yield '/'
            continue
        if variant=='lenient' and t.endswith('?]'): t=t[1:-2]
        if variant not in ('separate','omit') and t in ('I','G','[GI]','GI'): t='G'
        if variant=='omit' and t in ('G','I'): t='?'
        yield t if len(t)==1 else '?'
def pairs(line,variant):
    ss=list(symbols(line,variant))
    for a,b in zip(ss,ss[1:]):
        if a in ring and b in ring and a!=b: yield a+b
def steps(a,b,sep):
    def loc(x): return 'GI' if x=='G' and not sep else x
    return [(positions[:,ring.index(y)]-positions[:,ring.index(x)])%17
            for x in loc(a) for y in loc(b)]
def dist(a,b,sep):
    return np.minimum.reduce([np.minimum(d,17-d) for d in steps(a,b,sep)])
def key(p): return ''.join(sorted(p))
def summary(arr,low=False):
    obs=arr[0]
    return (round(float(obs),5), round(float(arr[1:].mean()),5),
            round(float(np.mean(arr<=obs if low else arr>=obs)),6))
def evaluate(tag,pages,variant='primary'):
    counts=collections.Counter(p for seq in pages.values() for p in seq)
    n=sum(counts.values())
    und=collections.Counter(key(p) for p in counts.elements())
    sep=variant=='separate'
    D={p:dist(*p,sep) for p in und}
    hits={p:v for p,v in und.items() if D[p][0]==1}
    totals=sum(v*(D[p]==1) for p,v in und.items())
    types=sum((d==1).astype(int) for d in D.values())
    avg=sum(v*D[p].astype(float) for p,v in und.items())/n
    print(tag,variant,'n',n,'hits',summary(totals),'types',len(und),summary(types),'distance',summary(avg,True))
    if variant!='primary':return
    print('   hit types',hits,'directed counts',counts.most_common())
    cw=[p for p in counts if any(d[0]==1 for d in steps(*p,False))]
    print('   clockwise',sum(counts[p] for p in cw),cw)
    if tag.startswith('sample'): return
    if hits:
        top=max(hits,key=hits.get)
        print('   omit',top,'n',n-hits[top],summary(totals-hits[top]*(D[top]==1)))
    matrix=np.array([[dist(a,b,False)[0]==1 for b in ring] for a in ring])
    fixed=np.zeros(N+1,int)
    for page,ps in pages.items():
        a,b=np.array([[ring.index(x),ring.index(y)] for x,y in ps],int).reshape(-1,2).T
        fixed[0]+=matrix[a,b].sum()
        if ps:
            for start in range(1,N+1,5000):
                shuffled=rng.permuted(np.broadcast_to(b,(5000,len(b))),axis=1)
                fixed[start:start+5000]+=matrix[a,shuffled].sum(axis=1)
        print('  ',page,len(ps),sum(key(p) in hits for p in ps),dict(collections.Counter(p for p in ps if key(p) in hits)),round(sum(float((D[key(p)][1:]==1).mean()) for p in ps),2))
    assert fixed[0]==totals[0]
    print('   shuffle endpoints',summary(fixed))
    return counts
if __name__=="__main__":
    sets=[]
    for i in [1,2]:
        s=Path(f'readings/sample{i}.txt').read_text().splitlines()[0]
        evaluate('sample'+str(i),{'control':list(pairs(s,'primary'))})
        rows=[row for f in sorted(Path('readings').glob(f'*{i}.tsv')) for row in csv.reader(f.open(),delimiter='\t')]
        assert len(rows)==len({(r[0],r[1]) for r in rows})==24 and all(len(r)==6 for r in rows)
        ss=''.join(''.join(symbols(r[3],'primary')) for r in rows)
        print('reader',i,'bodies',len(ss.replace('/','')),'matched',sum(s in ring for s in ss),collections.Counter(ss))
        for mode in ('primary','ignore_gaps','separate','omit','lenient'):
            pages=collections.defaultdict(list)
            for page,line,y,s,x,notes in rows:
                pages[page].extend(pairs(s,mode))
            counts=evaluate('read'+str(i),pages,mode)
            if counts:sets.append(counts)

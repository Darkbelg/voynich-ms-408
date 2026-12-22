"""Follow-up checks, held apart from the prespecified tests."""
from common import *
import hashlib
def main():
    h,t,bs,labs=data()
    sites=[];checks=[]
    for strict in [1,0]:
        rare='G87 G7a G2 G87 G54' if strict else 'G87 G7 G2 G87 G54'
        queries=['G2 G87 G63','G2 G87 G54 G2 G87 G63',rare,'G1 '+rare,rare+' G57 G54','G87 G63 G57 G54','G87 G63 G57 G54 G57 G54','G87 G3 G57 G54','G87 G3 G57','G64 G75']
        for k,ll in t.items():
            for mode in ('index','trial','line'):
                for l in ll:
                    for u in units([l],mode):
                        if mode=='line':
                            windows=(u[i:i+n] for i in range(len(u)) for n in [2,3,4,5,6,7] if i+n<=len(u))
                        else:windows=[u]
                        for v in windows:
                            w=string(seq(v,strict))
                            if w not in queries or not clean(v):continue
                            sites.append(dict(strict=strict,unit=mode,context=k,query=w,first=int(l is ll[0]),**location(v)))
        for mode,w in product(['index','trial','line'],queries):
            ok=[r for r in sites if r['strict']==strict and r['unit']==mode and r['query']==w]
            hit=set(r['context'] for r in ok)
            checks.append(dict(strict=strict,unit=mode,query=w,botanical=len(hit&h.keys()),
              at_start=len({r['context'] for r in ok if r['context'] in h and r['first']}),
              contexts=string(sorted(hit)),signs=string(k for k in signs if k in hit)))
    save(D/'extra.tsv',checks)
    save(D/'extra-ink.tsv',sites)
    # Bidirectional cross-panel tests. The permutation of paired labels in one direction
    # must be inverted in the other. Score by longest shared prefix, once per pair.
    scores=list(rows(D/'near-scores.tsv'))
    tests=[]
    for alt,expanded in product('01','01'):
        sel={(r['field'],r['first'],r['second']):int(r['best']) for r in scores if
             r['type']=='opening' and r['expanded']==expanded and r['amend']==alt}
        for areas in [('band3','paragraph'),('band1','band2','band3','band4','paragraph','face')]:
            for n in [3,4,5]:
                val={}
                for a,b in product(order,repeat=2):
                    t1=max(sel[k,a,b] for k in areas if k.startswith('band'))
                    t2=max(sel[k,b,a] for k in areas if not k.startswith('band'))
                    val[a,b]=(t1,t2)
                score=lambda pairs:sum(max(val[a,b])>=n for a,b in zip(order,pairs))
                count=score(order)
                control=Counter(map(score,permutations(order)))
                passed=string(k for k in order if max(val[k,k])>=n)
                tests.append(dict(amend=alt,expanded=expanded,areas=string(areas),at_least=n,matched=passed,
                    total=count,trials=sum(control.values()),as_high=sum(f for x,f in control.items() if x>=count),
                    other_six=sum(any(max(val[k,b])>=n for b in order if b!='Mercury') for k in order if k!='Mercury'),
                    given_mercury=sum(score(r)>=count for r in permutations(order) if r[order.index('Mercury')]=='Mercury')))
    save(D/'directions.tsv',tests)
    out=[]
    for r in rows(HERE.parent/'north-italy/herbals/sources.tsv'):
        if r['path'] in [f'originals/marciana/{i:04d}.jpg' for i in [276,285,286,287,288,647,648,649,657,658,659,660]]:
            f=HERE.parent/'north-italy/herbals'/r['path']
            assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256']
            out.append(dict(file=str(f.relative_to(ROOT)),**r))
    assert len(out)==12
    save(D/'dates.tsv',out)
if __name__=='__main__':main()

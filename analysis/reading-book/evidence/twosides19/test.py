"""Cross-fitted four-group contrast and paired comparisons."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations
from random import Random
from statistics import mean
from .base import OUT, STAR, edition, rows, mark, band, leaf, extract, write

# Indices are kept distinct even for two-site groups. Hidden version keeps
# first/penultimate of L and second/last of R, never a facing site.
def features(a,b):
    return [(i,x,j,y) for i,x in enumerate((a[0],a[-2],a[1],a[-1]))
            for j,y in enumerate((b[1],b[-1],b[0],b[-2]))]
def learn(windows,k):
    plus,minus=Counter(),Counter()
    for f,group in windows.items():
        if f==0 or f==k:continue
        for a,b,c,d in group:
            plus.update(features(b,c))
            plus.update(features(a,d))
            minus.update(features(a,c))
            minus.update(features(b,d))
    # Confirm the two training tables have exactly the same margins.
    for sl in (slice(0,2),slice(2,4)):
        def marginal(t):
            c=Counter()
            for u,n in t.items():c[u[sl]]+=n
            return c
        assert marginal(plus)==marginal(minus)
    weights={u:(plus[u]-minus[u])/(plus[u]+minus[u]+8) for u in plus.keys()|minus.keys()}
    @lru_cache(maxsize=131072)
    def score(a,b):
        v=[weights.get(q,0) for q in features(a,b)]
        return sum(v),v[0]+v[1]+v[4]+v[5]
    return score
@lru_cache(maxsize=100000)
def near(a,b):
    if len(a)==len(b):return sum(x!=y for x,y in zip(a,b))<=1
    if len(a)<len(b):a,b=b,a
    return len(a)==len(b)+1 and any(a[:j]+a[j+1:]==b for j in range(len(a)))

def result(x):
    return 2 if x>1e-10 else 0 if x< -1e-10 else 1

def exchange(data,windows,mode):
    scans=[]
    examples=[]
    for k in range(7):
        score=learn(windows,k)
        for (s,kind),group in sorted(data.items()):
            if band(s)!=k:continue
            cnt=defaultdict(Counter)
            used=defaultdict(set)
            for x,y in combinations(group,2):
                if x.m>=y.n:continue
                a,b,c,d=x.a,x.b,y.a,y.b
                if a==c or b==d:continue
                change=max(abs(len(a)-len(c)),abs(len(b)-len(d)))
                if change>2:continue
                A,B,C,D=score(a,b),score(c,d),score(a,d),score(c,b)
                delta=A[0]+B[0]-C[0]-D[0]
                hidden=A[1]+B[1]-C[1]-D[1]
                outcome=result(delta)
                checks=['all','hidden']
                if not change:checks.append('exact')
                if not (near(a,b) or near(c,d) or near(a,d) or near(c,b)):checks.append('noecho')
                if kind in ('star','unmarked'):
                    if max(x.info['blank'],y.info['blank'])<.15:checks.append('full')
                    examples.append(dict(mode=mode,scan=s,kind=kind,cut1=x.info['cut'],cut2=y.info['cut'],
                        original1=A[0],original2=B[0],cross1=C[0],cross2=D[0],net=delta,hidden=hidden,
                        exact=int(not change),noecho=int('noecho' in checks),full=int('full' in checks)))
                for check in checks:
                    cnt[check][result(hidden) if check=='hidden' else outcome]+=1
                    used[check].add(x.info['cut'])
                    used[check].add(y.info['cut'])
            for check,c in cnt.items():
                scans.append(dict(mode=mode,scan=s,leaf=leaf(s),band=k,kind=kind,check=check,
                    eligible=len(group),used=len(used[check]),wins=c[2],ties=c[1],loss=c[0],
                    exchanges=c.total(),score=(c[2]+.5*c[1])/c.total()))
        score.cache_clear()
    write(OUT/(mode+'-turns.tsv'),examples)
    return scans

def ci(v):
    grouped=defaultdict(list)
    for s,x in v.items():grouped[leaf(s)].append(x)
    a=[(len(q),sum(q)) for q in grouped.values()]
    if len(a)<2:return '',''
    rng=Random(185022001)
    samples=[]
    for _ in range(5000):
        draws=rng.choices(a,k=len(a))
        samples.append(sum(z[1] for z in draws)/sum(z[0] for z in draws))
    samples.sort()
    return samples[124],samples[4874]
def summary(scans,mode):
    out=[]
    for check in ('all','hidden','exact','noecho','full'):
        sets=defaultdict(dict)
        for t in scans:
            if t['check']!=check:continue
            s=t['scan']
            sets[t['kind']][s]=t
            if s in STAR and t['kind'] in ('inside','skip'):sets[t['kind']+'-starpages'][s]=t
        for a,b in [(k,None) for k in list(sets)]+[('unmarked','star'),('inside','skip'),('inside-starpages','skip-starpages')]:
            shared=set(sets[a]) if not b else sets[a].keys()&sets[b].keys()
            if not shared:continue
            v={s:sets[a][s]['score']-(sets[b][s]['score'] if b else 0) for s in sorted(shared)}
            low,high=ci(v)
            d=dict(mode=mode,check=check,left=a,right=b or '',scans=len(v),leaves=len(set(map(leaf,v))),
                   mean=mean(v.values()),low=low,high=high)
            for name,key in [('left',a),('right',b)]:
                d[name+'_score']=mean(sets[key][s]['score'] for s in v) if key else ''
                for fld in ('used','exchanges','wins','ties','loss'):
                    d[name+'_'+fld]=sum(sets[key][s][fld] for s in v) if key else ''
            out.append(d)
            if check=='all' or b=='star':print(mode,check,a,b,len(v),*(round(z,4) if z!='' else '-' for z in [d['mean'],low,high,d['left_score'],d['right_score']]),d['left_exchanges'],d['right_exchanges'],flush=True)
    return out

if __name__=='__main__':
    ps=edition()
    rr=rows(ps)
    geo=mark(rr)
    results=[]
    detail=[]
    for mode in ('px','book'):
        data,windows=extract(ps,rr,geo,mode)
        detail.extend(temp:=exchange(data,windows,mode))
        results.extend(summary(temp,mode))
        write(OUT/'scores.tsv',results)
        write(OUT/'scans.tsv',detail)

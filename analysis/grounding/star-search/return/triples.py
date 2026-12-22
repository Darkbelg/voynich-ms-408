"""Follow both flanks of the original shared pair, then repeat the test across every wheel."""
from pairs import *
import random
from itertools import permutations
K={r['w']:r['k'] for r in words}
C='◆●★✦□'
D='▲■●●✚'
target=sorted((D,C,A))
nxt=dict(pairs)
assert len(nxt)==len(pairs)
windows=[(w,v,nxt[v]) for w,v in pairs if v in nxt]
rings=[t for t in windows if t[0] in inband]
other=[t for t in windows if index[t[0]]['sec']!='zodiac']
print('windows',len(windows),'wheel triples',len(rings),'other triples',len(other),'panels',len(set(index[t[0]]['p'] for t in other)))
def tup(t):return tuple(K[w] for w in t)
def kind(a,b):
    if a==b:return 'same'
    if a[1:]+a[:1]==b or a[2:]+a[:2]==b:return 'rotated'
    if a[::-1]==b:return 'reversed'
    return 'other'
def report(t):
    return dict(panel=index[t[0]]['p'],section=index[t[0]]['sec'],runs=' '.join(map(str,t)),sequence=sig(t),ink=' '.join(ink(w)for w in t),boxes=' | '.join(index[w]['box']for w in t),internal=int(all('possible' not in index[w]['after']+index[v]['before']for w,v in zip(t,t[1:]))),firm=int(all(strong(w)for w in t)))
def table():
    dest=defaultdict(list)
    for t in other:dest[tuple(sorted(tup(t)))].append(t)
    for t in rings:
        a=tup(t)
        for u in dest[tuple(sorted(a))]:
            yield dict(length=sum(map(len,a)),order=kind(a,tup(u)),band=inband[t[0]][1],**report(t),**{'other_'+k:v for k,v in report(u).items()})
records=list(table())
save('return/triples.tsv',records)
for length in [0,12,13,14,15,16,17]:
    longer=[r for r in records if r['length']>=length]
    print(length,len(longer),Counter(r['order']for r in longer),sum(r['internal']*r['other_internal']for r in longer))
for r in records:
    if r['length']>=15:print(r['length'],r['panel'],r['sequence'],r['other_panel'],r['other_sequence'],r['order'],r['internal'],r['other_internal'])
shared=[report(t) for t in windows if sorted(tup(t))==target]
save('return/three-groups.tsv',shared)
print('target',[(t['panel'],t['runs'])for t in shared],[(x,len(by[x]))for x in target])
print('all lengths',[(l,sum(sum(map(len,tup(t)))>=l for t in rings),sum(sum(map(len,tup(t)))>=l for t in other))for l in (15,16)])
def simulate(rule,freeze,n,seed):
    # Shuffle complete groups in ring positions. Keep the other pages unchanged.
    # Conditional trials also hold in place every wheel pair with a same-order
    # counterpart of 11+ signs, including pairs on wheels other than Taurus.
    fixed=set()
    if freeze:
        for r in read('return/ring-links.tsv'):
            if r['order']=='same' and int(r['length'])>=11:fixed.update(map(int,r['source'].split()))
    rng=random.Random(seed)
    possible=set()
    for t in other:
        b=tup(t)
        if sum(map(len,b))>=16:possible.update(permutations(b))
    pool=defaultdict(list)
    for w in inband:
        if index[w]['use'] and w not in fixed:
            name=() if rule=='band' else (len(K[w]),) if rule=='length' else (len(K[w]),K[w][0])
            pool[inband[w],*name].append(w)
    ks=dict(K)
    groups=[(ws,[ks[w]for w in ws])for ws in pool.values() if len(ws)>1]
    which=[t for t in rings if rule=='band' or sum(map(len,tup(t)))>=16]
    def trial():return sum((ks[a],ks[b],ks[c])in possible for a,b,c in which)
    observed=trial()
    counts=Counter()
    for _ in range(n):
        for ws,values in groups:
            rng.shuffle(values)
            for w,x in zip(ws,values):ks[w]=x
        counts[trial()]+=1
    return dict(rule=rule,frozen_sign_groups=len(fixed),trials=n,seed=seed,observed_windows=observed,any_trial_match=n-counts[0],at_least_observed=sum(v for k,v in counts.items() if k>=observed),histogram=json.dumps(counts,sort_keys=True))
if __name__=='__main__':
    rows=[]
    for f in [False,True]:
        for i,k in enumerate(['band','length','initial']):
            rows.append(simulate(k,f,10000,40834+i+3*f))
            print(rows[-1],flush=True)
    save('return/triple-shuffle.tsv',rows)

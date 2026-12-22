"""How often would a 'may rule out' feature wrongly exclude a labelled picture of the right plant? One picture is left out at a time: a feature counts as usable when
both writers call it necessary and no other labelled picture (three or more book families left) contradicts it. Then the left-out picture is tested, both describers."""
import csv, collections
from blindid import A, load
from necessary import necessary, base
N = necessary(); d = load('readers/deck/[ab]-*.tsv'); K = {r['id']: r for r in csv.DictReader(open(A / 'design/deck.tsv'), delimiter='\t')}
P = collections.defaultdict(list)
for k in d:
    if len(d[k]) == 2: P[base(K[k]['name'])].append(k)
def state(k, c, ok):
    w = [x[c].rstrip('?') for x in d[k]]
    if any(x in 'hx' for x in w): return None
    return not any(x in ok for x in w)
fam = 'family' if 'family' in next(iter(K.values())) else 'book'
tested = collections.Counter(); bad = collections.Counter(); hit = []; pics = set(); wrong = set()
for (p, c), ok in N.items():
    for k in P.get(p, []):
        o = [(x, state(x, c, ok)) for x in P[p] if K[x][fam] != K[k][fam]]; o = [(x, s) for x, s in o if s is not None]
        if len({K[x][fam] for x, _ in o}) < 3 or any(s for _, s in o): continue
        s = state(k, c, ok)
        if s is None: continue
        tested[c] += 1; pics.add(k)
        if s: bad[c] += 1; wrong.add(k); hit.append((p, k, c, ' '.join(sorted(ok)), '/'.join(x[c] for x in d[k])))
n, b = sum(tested.values()), sum(bad.values())
print(f'feature tests {n}, wrongly contradicted {b} ({b/n:.1%}); pictures {len(pics)}, with at least one wrong exclusion {len(wrong)} ({len(wrong)/len(pics):.0%})')
for c in tested: print(c, f'{bad[c]}/{tested[c]}')
for h in hit: print(' | '.join(h))
# ---- wrong names, and the MS 408 claims
import json
use = {(r['plant'], r['column']) for r in csv.DictReader(open(A / 'design/necessary.tsv'), delimiter='\t') if r['use'] == 'may rule out'}; ms = load('readers/ms/[ab]-*.tsv')
def broken(x2, p):
    out = [];  n = 0
    for (q, c) in use:
        if q != p: continue
        w = [x[c].rstrip('?') for x in x2]
        if any(x in 'hx' for x in w): continue
        n += 1
        if not any(x in N[q, c] for x in w): out.append(c)
    return n, out
plants = {p for p, _ in use}; J = [json.loads(r['meta']) for r in csv.DictReader(open(A / 'design/lineups-deck.tsv'), delimiter='\t')]
best = collections.Counter(); 
for m in J:
    k = m['picture']; true = base(K[k]['name'])
    if len(d.get(k, [])) != 2: continue
    for i, nm in enumerate(m['options']):
        p = base(nm)
        if p == true or p not in plants: continue
        n, o = broken(d[k], p)
        if n: best['shown wrong names', 'all'] += 1; best['shown wrong names', 'broken'] += bool(o)
import random; rng = random.Random(3)
for k in d:
    if len(d[k]) != 2: continue
    for p in rng.sample(sorted(plants - {base(K[k]['name'])}), 6):
        n, o = broken(d[k], p)
        if n: best['random wrong names', 'all'] += 1; best['random wrong names', 'broken'] += bool(o)
num = {int(r['name_no']): base(r['name']) for r in K.values()}
for r in csv.DictReader(open(A / 'design/claims.tsv'), delimiter='\t'):
    if r['type'] == 'P' and len(r['id']) == 8 and r['id'][1:3].isdigit() and num.get(int(r['id'][1:3])) in plants:
        n, o = broken(ms[r['id'][4:]], num[int(r['id'][1:3])])
        if n: best['MS 408 names', 'all'] += 1; best['MS 408 names', 'broken'] += bool(o)
print('right names, one picture left out: 10 % of pictures')
for t in ('shown wrong names', 'random wrong names', 'MS 408 names'): print(t, best[t, 'broken'], 'of', best[t, 'all'], f"{best[t, 'broken']/best[t, 'all']:.0%}")

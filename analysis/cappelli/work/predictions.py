#!/usr/bin/env python3
"""Tests of what each Cappelli pairing predicts about position and company, on the dictionary's comparable runs."""
import csv, collections, os
VIS = './analysis/dictionary/10-review/visual/symbols'
G = {'Group 1':'G1','Bare':'G2','Group 3':'G3','Group 4':'G4','Marked':'G5','Crossed return':'G6','Group 7':'G7',
     'Group 36005026':'G8','Group 30001014':'G9','Group 169008002':'G10','Group 13':'G13','Group 54':'G54',
     'Group 57':'G57','Group 63':'G63','Group 64':'G64','Group 75':'G75','Group 87':'G87','Group 296':'G296','Group 799':'G799'}
key = {r['ascii']: G.get(r['group'], '?') for r in csv.DictReader(open(VIS + '/key.tsv'), delimiter='\t')}
def toks(a):
    out = []
    for t in a.split():
        t = t.rstrip('~')
        if t.startswith('['): t = t[1:3]
        out.append(key.get(t, '?'))
    return out
rows = [r for r in csv.DictReader(open(VIS + '/words.tsv'), delimiter='\t') if r['status'] == 'comparable']
runs = [toks(r['ascii']) for r in rows]
n = len(runs)
P = lambda k, d=n: f'{k} ({100*k/d:.1f}%)'
print('comparable runs', n)
# 1. G75 by place
st = sum(1 for t in runs if len(t) > 1 and t[0] == 'G75'); en = sum(1 for t in runs if len(t) > 1 and t[-1] == 'G75')
al = sum(1 for t in runs if t == ['G75']); both = sum(1 for t in runs if len(t) > 1 and t[0] == 'G75' and t[-1] == 'G75')
ins = sum(1 for t in runs for g in t[1:-1] if g == 'G75')
print('G75: opens a longer run', P(st), '| closes a longer run', P(en), '| stands alone', P(al), '| opens and closes the same run', P(both), '| inside', ins)
# what follows an opening G75, what precedes a closing G75
fo = collections.Counter(t[1] for t in runs if len(t) > 1 and t[0] == 'G75'); pr = collections.Counter(t[-2] for t in runs if len(t) > 1 and t[-1] == 'G75')
print(' after opening G75:', fo.most_common(6)); print(' before closing G75:', pr.most_common(8))
# 2. endings
endc = collections.Counter(t[-1] for t in runs)
print('run endings:', [(g, f'{100*c/n:.1f}%') for g, c in endc.most_common(10)])
print('runs ending G9 or G13:', P(endc['G9'] + endc['G13']), '| G799:', P(endc['G799']), '| G54:', P(endc['G54']), '| G63:', P(endc['G63']))
# 3. G63 company
b63 = collections.Counter(); a63 = collections.Counter(); tot63 = 0
for t in runs:
    for i, g in enumerate(t):
        if g == 'G63':
            tot63 += 1; b63[t[i-1] if i else '^'] += 1; a63[t[i+1] if i < len(t)-1 else '$'] += 1
print('G63 total', tot63, 'before:', [(g, f'{100*c/tot63:.1f}%') for g, c in b63.most_common(8)])
print('          after:', [(g, f'{100*c/tot63:.1f}%') for g, c in a63.most_common(6)])
# base rate: how often each sign is followed by anything, for comparison: share of all non-final signs that are G87/G57
allc = collections.Counter(g for t in runs for g in t); tot = sum(allc.values())
print('share of all signs:', [(g, f'{100*c/tot:.1f}%') for g, c in allc.most_common(20)])
# 4. G1 company
a1 = collections.Counter(t[i+1] if i < len(t)-1 else '$' for t in runs for i, g in enumerate(t) if g == 'G1')
print('after G1:', a1.most_common(4), '| runs opening G1', P(sum(1 for t in runs if t[0] == 'G1')))
# 5. G5 / G2: place
for g in ('G5', 'G2', 'G64', 'G799', 'G54', 'G9', 'G13'):
    b = collections.Counter(); a = collections.Counter(); k = 0
    for t in runs:
        for i, x in enumerate(t):
            if x == g: k += 1; b[t[i-1] if i else '^'] += 1; a[t[i+1] if i < len(t)-1 else '$'] += 1
    print(g, k, 'before', [(x, f'{100*c/k:.0f}%') for x, c in b.most_common(4)], 'after', [(x, f'{100*c/k:.0f}%') for x, c in a.most_common(4)])
# 6. run length
L = collections.Counter(len(t) for t in runs); print('signs per run, mean', sum(k*v for k, v in L.items())/n)

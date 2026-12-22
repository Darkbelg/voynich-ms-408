#!/usr/bin/env python3
"""Further checks: G8 against G9 by place; what precedes a closing G75 against what precedes Latin -us;
which endings share stems with a closing G75; the members of Group 13."""
import csv, collections, re
VIS = './analysis/dictionary/10-review/visual/symbols'
G = {'Group 1':'G1','Bare':'G2','Group 3':'G3','Group 4':'G4','Marked':'G5','Crossed return':'G6','Group 7':'G7',
     'Group 36005026':'G8','Group 30001014':'G9','Group 169008002':'G10','Group 13':'G13','Group 54':'G54',
     'Group 57':'G57','Group 63':'G63','Group 64':'G64','Group 75':'G75','Group 87':'G87','Group 296':'G296','Group 799':'G799'}
keyrows = list(csv.DictReader(open(VIS + '/key.tsv'), delimiter='\t'))
key = {r['ascii']: G.get(r['group'], '?') for r in keyrows}
def toks(a):
    out = []
    for t in a.split():
        t = t.rstrip('~')
        if t.startswith('['): t = t[1:3]
        out.append(key.get(t, '?'))
    return out
rows = [r for r in csv.DictReader(open(VIS + '/words.tsv'), delimiter='\t') if r['status'] == 'comparable']
runs = [toks(r['ascii']) for r in rows]; n = len(runs)
# G8 by place and company
pos = collections.Counter(); aft = collections.Counter(); bef = collections.Counter()
for t in runs:
    for i, g in enumerate(t):
        if g == 'G8':
            pos['alone' if len(t) == 1 else 'first' if i == 0 else 'last' if i == len(t)-1 else 'inside'] += 1
            aft[t[i+1] if i < len(t)-1 else '$'] += 1; bef[t[i-1] if i else '^'] += 1
print('G8 place', dict(pos)); print('G8 after', aft.most_common(6)); print('G8 before', bef.most_common(6))
# Latin: letter before -us
w = re.findall(r'[a-z]+', open('./analysis/bouchard-overlap/originals/voynich_phase28/data/source_texts/latin.txt', encoding='utf-8', errors='replace').read().lower())
us = collections.Counter(x[-3] for x in w if x.endswith('us') and len(x) > 2); tu = sum(us.values())
print('Latin letter before -us:', [(k, f'{100*v/tu:.0f}%') for k, v in us.most_common(6)], 'top two', f'{100*sum(v for k, v in us.most_common(2))/tu:.0f}%')
pr = collections.Counter(t[-2] for t in runs if len(t) > 1 and t[-1] == 'G75'); tp = sum(pr.values())
print('before closing G75:', [(k, f'{100*v/tp:.0f}%') for k, v in pr.most_common(6)], 'top two', f'{100*sum(v for k, v in pr.most_common(2))/tp:.0f}%')
# endings that share stems with closing G75
types = collections.Counter(tuple(t) for t in runs)
stems = {t[:-1] for t in types if len(t) >= 3 and t[-1] == 'G75'}
alt = collections.Counter(); base = collections.Counter()
for t in types:
    for k in (1, 2, 3):
        if len(t) > k:
            base[t[-k:]] += 1
            if t[:-k] in stems and len(t[:-k]) >= 2: alt[t[-k:]] += 1
print('stems (2+ signs) that take a closing G75:', len(stems), 'of run types', len(types))
print('endings found on the same stems (types; share of that ending\'s types):')
for s, c in alt.most_common(14): print('  ', ' '.join(s), c, f'{100*c/base[s]:.0f}%')
bare = sum(1 for s in stems if s in types); print('stems also attested with nothing after them:', bare, f'{100*bare/len(stems):.0f}%')
# Group 13 members
g13 = [(r['symbol'], r['ascii'], r['kind'], int(r['occurrences'])) for r in keyrows if r['group'] == 'Group 13']
print('Group 13 members', len(g13), 'top:', sorted(g13, key=lambda x: -x[3])[:8])

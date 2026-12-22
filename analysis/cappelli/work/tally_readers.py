#!/usr/bin/env python3
"""Best grade each reader gave each sheet row, split into pairings with plain drawn letters and pairings with
abbreviation marks, conventional signs, numerals or whole abbreviations. Reads readers/*.md, writes work/reader-grades.tsv."""
import re, glob, os, collections, sys
HERE = os.path.dirname(os.path.abspath(__file__)); RD = os.path.join(HERE, '..', 'readers')
rank = {'close': 3, 'partial': 2, 'weak': 1}; inv = {3: 'close', 2: 'partial', 1: 'weak', 0: '-'}
best = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0])); count = collections.Counter()
rows_out = []
for p in sorted(glob.glob(RD + '/*.md')):
    rid = os.path.basename(p)[:-3]
    if rid == 'F17': continue
    for line in open(p, encoding='utf-8'):
        f = [x.strip() for x in re.split(r'\t|\s\|\s', line.strip().strip('|'))]
        if len(f) < 6: continue
        for i, x in enumerate(f[:-1]):
            if re.fullmatch(r'[GX]\d+', x) and f[i + 1].lower() in rank:
                kind = f[i - 1].lower() if i else ''
                letter = 'drawn letter' in kind or kind.startswith('letter')
                g = rank[f[i + 1].lower()]; b = best[x][rid]
                b[1 if letter else 0] = max(b[1 if letter else 0], g); count[rid] += 1
                rows_out.append((rid, x, f[i + 1].lower(), 'letter' if letter else 'sign', f[0], f[1], f[3] if len(f) > 3 else ''))
                break
readers = sorted(count)
order = ['G1','G2','G3','G4','G5','G6','G7','G8','G9','G10','G13','G54','G57','G63','G64','G75','G87','G296','G799','X1','X2','X3','X4','X5']
with open(HERE + '/reader-grades.tsv', 'w') as o:
    o.write('row\tkind\t' + '\t'.join(readers) + '\tfable_close_of_9\tfable_partial_or_better_of_9\topus_close_of_2\topus_partial_or_better_of_2\n')
    for g in order:
        for k, name in ((0, 'sign'), (1, 'letter')):
            v = [best[g][r][k] for r in readers]
            fa = [best[g][r][k] for r in readers if r.startswith('R')]; op = [best[g][r][k] for r in readers if r.startswith('O')]
            o.write(f'{g}\t{name}\t' + '\t'.join(inv[x] for x in v) + f'\t{sum(x == 3 for x in fa)}\t{sum(x >= 2 for x in fa)}\t{sum(x == 3 for x in op)}\t{sum(x >= 2 for x in op)}\n')
with open(HERE + '/reader-pairings.tsv', 'w') as o:
    o.write('reader\trow\tgrade\tkind\ttile\tprinted_page\tmeaning\n')
    for r in rows_out: o.write('\t'.join(r) + '\n')
print(dict(count))

#!/usr/bin/env python3
"""Where each working sign group stands inside the dictionary's runs (word candidates).
Reads visual/symbols/words.tsv and key.tsv. Writes positions.tsv and neighbours.tsv next to this script.
'robust' = comparable runs whose two edges are a clear gap or a line edge."""
import csv, collections, re, os
VIS = './analysis/dictionary/10-review/visual/symbols'
HERE = os.path.dirname(os.path.abspath(__file__))
G = {'Group 1':'G1','Bare':'G2','Group 3':'G3','Group 4':'G4','Marked':'G5','Crossed return':'G6','Group 7':'G7',
     'Group 36005026':'G8','Group 30001014':'G9','Group 169008002':'G10','Group 13':'G13','Group 54':'G54',
     'Group 57':'G57','Group 63':'G63','Group 64':'G64','Group 75':'G75','Group 87':'G87','Group 296':'G296','Group 799':'G799'}
key = {r['ascii']: G.get(r['group'], r['group']) for r in csv.DictReader(open(VIS + '/key.tsv'), delimiter='\t')}
def toks(a):
    out = []
    for t in a.split():
        t = t.rstrip('~')
        if t.startswith('['): t = t[1:3]
        out.append(key.get(t, '?'))
    return out
rows = [r for r in csv.DictReader(open(VIS + '/words.tsv'), delimiter='\t') if r['status'] == 'comparable']
edge = lambda v: v in ('clear', 'start', 'end')
sets = {'all': rows, 'robust': [r for r in rows if edge(r['before']) and edge(r['after'])]}
order = list(G.values())
with open(HERE + '/positions.tsv', 'w') as f:
    f.write('set\tcode\toccurrences\tfirst\tlast\talone\tinside\tshare_first\tshare_last\tshare_alone\tshare_inside\truns\truns_starting\truns_ending\tline_first\tline_last\n')
    for name, rs in sets.items():
        c = collections.defaultdict(collections.Counter); n = len(rs)
        for r in rs:
            t = toks(r['ascii'])
            for i, g in enumerate(t):
                pos = 'alone' if len(t) == 1 else 'first' if i == 0 else 'last' if i == len(t) - 1 else 'inside'
                c[g][pos] += 1
                if i == 0 and r['before'] == 'start': c[g]['line_first'] += 1
                if i == len(t) - 1 and r['after'] == 'end': c[g]['line_last'] += 1
        for g in order:
            k = c[g]; tot = k['first'] + k['last'] + k['alone'] + k['inside']
            if not tot: continue
            f.write('\t'.join(map(str, [name, g, tot, k['first'], k['last'], k['alone'], k['inside']] +
                    ['%.3f' % (k[p] / tot) for p in ('first', 'last', 'alone', 'inside')] +
                    [n, '%.3f' % ((k['first'] + k['alone']) / n), '%.3f' % ((k['last'] + k['alone']) / n), k['line_first'], k['line_last']])) + '\n')
with open(HERE + '/neighbours.tsv', 'w') as f:
    f.write('set\tcode\tside\tneighbour\tcount\tshare\n')
    for name, rs in sets.items():
        nb = collections.defaultdict(lambda: {'before': collections.Counter(), 'after': collections.Counter()})
        for r in rs:
            t = ['^'] + toks(r['ascii']) + ['$']
            for i in range(1, len(t) - 1):
                nb[t[i]]['before'][t[i - 1]] += 1; nb[t[i]]['after'][t[i + 1]] += 1
        for g in order:
            for side in ('before', 'after'):
                tot = sum(nb[g][side].values())
                for x, v in nb[g][side].most_common(4):
                    f.write(f'{name}\t{g}\t{side}\t{x}\t{v}\t{v / tot:.3f}\n')
lens = collections.Counter(len(toks(r['ascii'])) for r in rows)
print('runs', len(rows), 'robust', len(sets['robust']), 'length distribution', sorted(lens.items())[:12])

"""Reproduce the conditional comparison in controls.md with python3 -B controls.py."""
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import permutations, product
from math import comb
from pathlib import Path
import sys

parent = Path(__file__).resolve().parents[1]
if '--refresh' in sys.argv or not (parent / 'book.tsv.tmp').exists():
    raise SystemExit('Use the existing ../book.tsv.tmp export described in ../README.md')
sys.path.insert(0, str(parent))
from corpus import index, segments, sites, words

names = ['V32', 'V36', 'V40', 'V44']
pairs = [tuple(index[w]['k'] for w in sites[tag]) for tag in names]
inners, outers = zip(*pairs)
A, B = pairs[2]
C = outers[0]


def adjacency(excluded):
    """Eligible edges only. Retain the original sequence when a run is unusable."""
    runs = {r['w']: r for r in words if r['use'] and r['n'] not in excluded}
    left, right = {}, {}
    for ws in segments.values():
        for i, j in zip(ws, ws[1:]):
            if i in runs and j in runs and runs[i]['p'] == runs[j]['p']:
                left[j], right[i] = i, j
    return runs, left, right


def chance(runs, left, right, level, target_only=False, match_edges=True):
    """Fix A (length six). Place each shorter outer form among equal-length runs."""
    outer_by_length = {len(B): B} if target_only else {len(B): B, len(C): C}
    assert len({len(A), len(B), len(C)}) == 3
    pools = defaultdict(list)
    for w, r in runs.items():
        size = len(r['k'])
        if size not in outer_by_length:
            continue
        place = {'all': (), 'panel': (r['p'],), 'local': (r['p'], r['site'])}[level]
        edges = (w in left, w in right) if match_edges else ()
        pools[size, place, edges].append(w)

    miss = Fraction(1)
    for (size, place, edges), ws in pools.items():
        n = len(ws)
        m = sum(runs[w]['k'] == outer_by_length[size] for w in ws)
        if not m:
            continue
        # A slot beside two As still contributes just once to the union.
        hits = [w for w in ws if (w in left and runs[left[w]]['k'] == A)
                or (not target_only and w in right and runs[right[w]]['k'] == A)]
        miss *= Fraction(comb(n - len(hits), m), comb(n, m))
        if place == ('f70v1', 'band1') and match_edges:
            print('Aries band1 eligible', ws, 'favourable', hits)
    return 1 - miss


def report(excluded):
    runs, left, right = adjacency(excluded)
    counts = Counter(r['k'] for r in runs.values())
    print('Excluded scans', sorted(excluded), 'edges', len(right))
    for name, (a, b) in zip(names, pairs):
        print(name, a, counts[a], b, counts[b])
    assert {a for a in inners if counts[a]} == {A}
    assert {b for b in outers if counts[b]} == {B, C}
    queries = {seq for a, b in product(inners, outers) for seq in ((a, b), (b, a))}
    eligible = {seq for seq in queries if all(counts[t] for t in seq)}
    print('orders', len(queries), 'eligible', len(eligible))
    found = defaultdict(list)
    for i, j in right.items():
        key = runs[i]['k'], runs[j]['k']
        if key in eligible:
            found[key].append((i, j))
    print('hits', dict(found))
    tied = [any((a, b) in found or (b, a) in found for a, b in zip(inners, order))
            for order in permutations(outers)]
    print('assignments with a hit', sum(tied), '/', len(tied))
    print('B occurrences with usable predecessor', sum(runs[w]['k'] == B for w in left))
    print('A occurrences with usable successor', sum(runs[w]['k'] == A for w in right))
    for level, edges in [('all', True), ('panel', True), ('local', True), ('local', False)]:
        forward = chance(runs, left, right, level, True, edges)
        either = chance(runs, left, right, level, False, edges)
        print(level, 'match edges', edges, 'A then B', f'{float(forward):.2%}',
              'any viable order', f'{float(either):.2%}')


if __name__ == '__main__':
    print('book.tsv.tmp', sha256((parent / 'book.tsv.tmp').read_bytes()).hexdigest())
    report({124})
    report({124, 128})

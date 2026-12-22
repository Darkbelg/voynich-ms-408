"""From analysis/reading-book run python3 -B -m evidence.tips.tips."""
from collections import Counter, defaultdict
from itertools import groupby
from math import comb, log2
from random import Random

from ..model import HERE, PARTS, RESERVE, book, fold, rows, table, write

OUT = HERE / 'tips'
ANALYSIS = HERE.parents[1]
VIS = ANALYSIS / 'dictionary/10-review/visual'
A, B = 'G3a', 'G3b'
PAIR = ('G13', 'G75')


def collect():
    # Earlier sampling frame only. Use current assignments throughout.
    continuous = {int(r['scan']) for r in table(ANALYSIS / 'grounding/left-loop/merged.tsv')
                  if r['sample'] in ('first', 'second')}
    assert len(continuous) == 15
    bowls = {(int(r['scan']), int(r['ink'])): int(r['slants'])
             for r in table(VIS / 'symbols/current/locations.tsv') if r['code'] == 'G13'}
    pages = book()
    print('All G3 positions', Counter(m[2] or 'unlabelled' for p in pages for _, _, runs in p['lines']
                                      for *_, ms in runs for m in ms if m[1] == 'G3'))
    for scan, rr in rows(pages).items():
        if scan in PARTS:
            continue

        def form(x):
            k = scan, x.ink
            if k in bowls and x.codes:
                assert x.codes == (57,) + (8,) * bowls[k] + (9,)
                return 'G13'
            return '+'.join(f'G{g}' for g in x.codes) or '?'

        for row in rr:
            if row.kind != 'line' or row.bad:
                continue
            for _, sites in groupby(row.sites, key=lambda a: a.seg):
                line = list(sites)
                for i in range(1, len(line) - 1):
                    ring, a, b = line[i-1:i+2]
                    if ring.codes != (87,) or a.codes != (3,) or not b.codes:
                        continue
                    left = form(line[i-2]) if i >= 2 else 'edge'
                    context = 'other' if left not in ('edge', 'G1', '?') else left
                    yield dict(scan=scan, row=row.n, segment=a.seg, ring=ring.ink, ink=a.ink,
                               box=' '.join(map(str, a.box)), following=b.ink, left=left, context=context,
                               tip=a.ms[0][2] or 'unlabelled', outcome=form(b), parts=b.codes,
                               continuous=int(scan in continuous), fold=fold(scan))


def strata(data, key):
    groups = defaultdict(list)
    for r in data:
        groups[r['scan'], r[key]].append(r)
    return groups


def binary(data, key, save=True):
    # Fixed margins. Count how many G13 sites receive G3a under random assignment.
    distribution = Counter({0: 1})
    excess = weight = expected = 0.
    observed = 0
    cells = []
    for (s, left), group in strata(data, key).items():
        c = Counter((r['tip'], r['outcome']) for r in group)
        x, y, z, w = [c[t, o] for t in (A, B) for o in PAIR]
        n, a, k = len(group), x + y, x + z
        if not (0 < a < n and 0 < k < n):
            continue
        cells.append(dict(scan=s, left=left, a13=x, a75=y, b13=z, b75=w, n=n))
        observed += x
        expected += a * k / n
        excess += (x*w - y*z) / n
        weight += a * (n-a) / n
        counts = Counter()
        for h in range(max(0, a+k-n), min(a, k)+1):
            for old, ways in distribution.items():
                counts[old+h] += ways * comb(k, h) * comb(n-k, a-h)
        distribution = counts
    tail = sum(v for h, v in distribution.items() if abs(h-expected) >= abs(observed-expected)-1e-10)
    print(key, 'informative cells', len(cells), 'scans', len({r['scan'] for r in cells}),
          'sites', sum(r['n'] for r in cells), 'G13 rate difference a minus b', round(excess/weight, 4),
          'exact two-sided tail', round(tail/sum(distribution.values()), 5))
    if save:
        write(OUT / f'matched-{key}.tsv', cells)
        # Compare two masked sites with the same prior context on the same scan.
        # Learn which tip favours G13 from other bands' signed excess.
        def excess_for(c):
            return (c['a13']*c['b75'] - c['a75']*c['b13'])/c['n']
        points = pairs = 0
        for c in cells:
            ref = sum(excess_for(d) for d in cells if fold(d['scan']) not in (0, fold(c['scan'])))
            plus, minus = c['a13']*c['b75'], c['a75']*c['b13']
            pairs += plus + minus
            points += plus if ref > 0 else minus if ref < 0 else (plus+minus)/2
        print('held-band pair ranking', points, '/', pairs)


def predict(data, outcomes):
    # Hold out development bands and all reserved scans. Predict within opening class.
    correct = [0, 0]
    gain = 0.
    for f in sorted({r['fold'] for r in data}):
        base, split = Counter(), Counter()
        for r in data:
            if r['fold'] not in (0, f):
                k, t, o = r['context'], r['tip'], r['outcome']
                base[k, o] += 1
                split[k, t, o] += 1
        for k, t in {(r['context'], r['tip']) for r in data if r['fold'] == f}:
            pooled = [base[k, o]+.5 for o in outcomes]
            p = [v/sum(pooled) for v in pooled]
            separate = [split[k, t, o]+10*prior for o, prior in zip(outcomes, p)]
            q = [v/sum(separate) for v in separate]
            for r in data:
                if r['fold'] == f and r['context'] == k and r['tip'] == t:
                    i = outcomes.index(r['outcome'])
                    gain += log2(q[i]/p[i])
                    for j, dist in enumerate((p, q)):
                        if dist[i] == max(dist):
                            correct[j] += 1/dist.count(dist[i])
    return tuple(round(x, 2) for x in correct), round(gain/len(data), 5)


def association(data, key):
    # Within each stratum the marginal counts stay fixed. Only joint counts vary.
    groups = []
    for group in strata(data, key).values():
        tags = [r['tip'] for r in group]
        outcomes = [r['outcome'] for r in group]
        if len(set(tags)) > 1 and len(set(outcomes)) > 1:
            groups.append((tags, outcomes))
    rng = Random(408)
    def score(shuffle):
        value = 0
        for tags, outcomes in groups:
            if shuffle:
                rng.shuffle(tags)
            value += sum(n*log2(n) for n in Counter(zip(tags, outcomes)).values())
        return value
    observed = score(False)
    tail = (1 + sum(score(True) >= observed-1e-9 for _ in range(4999)))/5000
    print(key, len(groups), 'informative cells', sum(len(t) for t, _ in groups), 'sites',
          'conditional association permutation tail', tail)


def main():
    data = list(collect())
    write(OUT / 'sites.tsv', data)
    coverage = []
    for sample in (0, 1):
        pool = [r for r in data if r['continuous'] == sample]
        for o in ['all', *sorted({r['outcome'] for r in pool})]:
            c = Counter(r['tip'] for r in pool if o in ('all', r['outcome']))
            coverage.append(dict(continuous=sample, outcome=o, n=sum(c.values()),
                                 G3a=c[A], G3b=c[B], G3u=c['G3u'], unlabelled=c['unlabelled']))
    write(OUT / 'coverage.tsv', coverage)
    known = [r for r in data if r['continuous'] and r['tip'] in (A, B) and r['left'] != '?']
    for task in ('all', 'pair'):
        test = [r for r in known if task == 'all' or r['outcome'] in PAIR]
        outcomes = sorted({r['outcome'] for r in test})
        print(task, 'outcomes', outcomes)
        for key in ('context', 'left'):
            (association if task == 'all' else binary)(test, key)
        if task == 'pair':
            print('G1 only')
            binary([r for r in test if r['context'] == 'G1'], 'left', False)
            print('Without scans 189 and 201 (last development band)')
            binary([r for r in test if r['fold'] != 6], 'left', False)
            print('Including split lookalike as G13')
            binary(test + [dict(r, outcome='G13') for r in known if r['parts'] == (57, 8, 8, 9)
                           and r['outcome'] != 'G13'], 'left', False)
        for k in ('all', 'G1', 'other', 'edge'):
            group = [r for r in test if k in ('all', r['context'])]
            if group:
                print(k, 'n', len(group), 'counts a,b', [Counter(r['outcome'] for r in group
                      if r['tip'] == t) for t in (A, B)])
        for label, group in [('development', [r for r in test if r['scan'] not in RESERVE]),
                             ('all including reserve', test)]:
            print(label, len(group), 'correct (pooled, split), bits gained/site', predict(group, outcomes))


if __name__ == '__main__':
    main()

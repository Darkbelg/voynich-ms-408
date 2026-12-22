"""Audit the fixed five-plus-seven list. Python 3.10+ standard library."""
import csv
from collections import Counter, defaultdict
from functools import cache
from hashlib import sha256
from itertools import combinations
from math import comb, factorial, prod
from pathlib import Path
from random import Random

HERE = Path(__file__).resolve().parent
SOURCE = HERE / '../../session-review/repeats/five-seven.tsv'
SEED = 408507
DRAWS = 9999


def group(items):
    result = defaultdict(list)
    for edge in items:
        result[edge[0]].append(edge[1])
    return result


def rectangles(edges):
    partners = {l: set(rs) for l, rs in group(edges).items() if len(rs) >= 2}
    for a, b in combinations(sorted(partners), 2):
        for c, d in combinations(sorted(partners[a] & partners[b]), 2):
            yield a, b, c, d


def options(hist, k, rows):
    """Choose k neighbours from columns grouped by remaining degree.
    A saturated column is forced. Return counts per class and multiplicity."""
    if not hist:
        if k == 0:
            yield (), 1
        return
    (degree, n), rest = hist[0], hist[1:]
    minimum = max(n if degree == rows else 0, k - sum(m for _, m in rest))
    for take in range(minimum, min(n, k) + 1):
        for counts, ways in options(rest, k - take, rows):
            yield (take,) + counts, comb(n, take) * ways


def reduce_hist(hist, counts):
    remaining = Counter()
    for (degree, n), take in zip(hist, counts):
        if take < n:
            remaining[degree] += n - take
        if degree > 1 and take:
            remaining[degree - 1] += take
    return tuple(sorted(remaining.items(), reverse=True))


class Sampler:
    """Uniform independent simple bipartite graphs with fixed labelled degrees."""

    def __init__(self, edges):
        self.left = Counter(l for l, r in edges)
        self.right = Counter(r for l, r in edges)
        self.rows = sorted(self.left, key=lambda a: (-self.left[a], a))
        self.hist = tuple(sorted(Counter(self.right.values()).items(), reverse=True))
        self.count = cache(self._count)
        self.choices = cache(self._choices)

    def transitions(self, i, hist):
        for counts, multiplicity in options(hist, self.left[self.rows[i]], len(self.rows) - i):
            nxt = reduce_hist(hist, counts)
            weight = multiplicity * self.count(i + 1, nxt)
            if weight:
                yield counts, nxt, weight

    def _count(self, i, hist):
        if i == len(self.rows):
            return int(not hist)
        if self.left[self.rows[i]] == 1:
            # Degree-one rows can receive an arbitrary permutation of the multiset.
            return factorial(len(self.rows) - i) // prod(factorial(k)**n for k, n in hist)
        return sum(weight for _, _, weight in self.transitions(i, hist))

    def _choices(self, i, hist):
        return list(self.transitions(i, hist))

    def draw(self, rng):
        remaining = self.right.copy()
        hist = self.hist
        edges = []
        for i, a in enumerate(self.rows):
            if self.left[a] == 1:
                last = list(remaining.elements())
                rng.shuffle(last)
                edges.extend(zip(self.rows[i:], last))
                break
            u = rng.randrange(self.count(i, hist))
            for counts, nxt, weight in self.choices(i, hist):
                u -= weight
                if u < 0:
                    break
            classes = group((n, r) for r, n in remaining.items() if n)
            for (degree, _), take in zip(hist, counts):
                for b in rng.sample(classes[degree], take) if take else ():
                    edges.append((a, b))
                    remaining[b] -= 1
            hist = nxt
        assert len(edges) == len(set(edges))
        assert Counter(l for l, r in edges) == self.left
        assert Counter(r for l, r in edges) == self.right
        return edges


def score(edges):
    return dict(rectangles=sum(1 for _ in rectangles(edges)),
                echo=sum(a in b for a, b in edges))


def test(mode, edges):
    sampler = Sampler(edges)
    rng = Random(f'{SEED} {mode}')
    n = sampler.count(0, sampler.hist)
    observed = score(edges)
    stats = defaultdict(list)
    for _ in range(DRAWS):
        for name, value in score(sampler.draw(rng)).items():
            stats[name].append(value)
    for name, values in stats.items():
        values.sort()
        obs = observed[name]
        ge = sum(v >= obs for v in values)
        record = dict(mode=mode, statistic=name, graphs=n, observed=obs, draws=len(values),
                      mean=round(sum(values)/DRAWS, 4), p025=values[DRAWS//40],
                      p975=values[-1-DRAWS//40], at_least=ge, upper=(1+ge)/(DRAWS+1))
        print(record, flush=True)
        yield record
    sampler.choices.cache_clear()
    sampler.count.cache_clear()


def select(rows, whole, strict):
    eligible = defaultdict(list)
    for d in rows:
        if whole and (d['left_edge'] != '1' or d['right_edge'] != '1'):
            continue
        if strict and d['strict'] != '1':
            continue
        s = d['signs']
        eligible[s[:5], s[5:]].append(d)
    return {e: ds for e, ds in sorted(eligible.items()) if len({d['leaf_group'] for d in ds}) >= 2}


def save(name, records):
    with (HERE/name).open('w', encoding='utf8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=records[0], delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(records)


def main():
    assert sha256(SOURCE.read_bytes()).hexdigest() == 'da03acf0bb682c341c4ae2849cdf5faaafcd82fd23f9f6d5641681779ccab1fe'
    with SOURCE.open(encoding='utf8') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    assert len(rows) == 413 and all(d['split'] == d['cuts'] == '5' for d in rows)
    top = {r for r, _ in Counter(b for a, b in select(rows, False, False)).most_common(2)}
    summary, degrees, cycles, pairs, tests = [], [], [], [], []
    graphs = {}
    for mode, whole, strict in [('all', False, False), ('strict', False, True),
                                ('whole', True, False), ('whole_strict', True, True)]:
        full = select(rows, whole, strict)
        for omit in (False, True):
            label = mode + ('_omit2' if omit else '')
            e = {p: ds for p, ds in full.items() if not omit or p[1] not in top}
            graphs[label] = e
            rs = list(rectangles(e))
            used = Counter((x, y) for a, b, c, d in rs for x in (a, b) for y in (c, d))
            l, r = Counter(a for a, b in e), Counter(b for a, b in e)
            summary.append(dict(mode=label, sites=sum(map(len, e.values())), pairs=len(e),
                                left=len(l), right=len(r), left_multi=sum(v>=2 for v in l.values()),
                                right_multi=sum(v>=2 for v in r.values()), pairs_in_rectangles=len(used),
                                both_top=sum({c, d} == top for a,b,c,d in rs),
                                echo_sites=sum(len(ds) for (a,b),ds in e.items() if a in b),
                                **score(e)))
            for side, counts in [('left', l), ('right', r)]:
                for s, n in counts.most_common():
                    degrees.append(dict(mode=label, side=side, signs=s, partners=n))
            for a,b,c,d in rs:
                cycles.append(dict(mode=label, left1=a, left2=b, right1=c, right2=d,
                                   top_endings=len(top & {c,d}), echoes=sum(x in y for x in (a,b) for y in (c,d))))
            for (a, b), ds in e.items():
                pairs.append(dict(mode=label, left=a, right=b, rectangles=used[a,b],
                                  echo_offset_1based=b.find(a)+1, sites=len(ds),
                                  leaf_groups=len({d['leaf_group'] for d in ds}),
                                  first_ink=' '.join(d['first'] for d in ds)))
    save('summary.tsv', summary)
    save('degrees.tsv', degrees)
    save('rectangles.tsv', cycles)
    save('pairs.tsv', pairs)
    for label, e in graphs.items():
        tests.extend(test(label, e))
    save('tests.tsv', tests)


if __name__ == '__main__':
    main()

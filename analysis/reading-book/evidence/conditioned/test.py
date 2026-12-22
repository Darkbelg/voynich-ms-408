"""From analysis/reading-book run python3 -B -m evidence.conditioned.test"""
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import product
from math import log2
from pathlib import Path
from statistics import mean

from ..model import PARTS, RESERVE, book, distance, fold, rows, training, trans, write

OUT = Path(__file__).resolve().parent
AFTER_GAP = 0


@dataclass
class Cut:
    row: object
    left: list
    right: list
    label: int
    px: object

    def __post_init__(self):
        self.x = tuple(m.codes for m in self.left)
        self.y = tuple(m.codes for m in self.right)
        self.ink = self.left[0].ink
        self.ids = {m.ink for m in self.left + self.right[:4]}
        self.tags = tuple(tuple(m[2] for m in site.ms)
                          for site in (self.left[0], self.right[0]))
        # Exploratory follow-up. Stop on the first >150 px interval as well.
        self.targets = {pos: self.y[pos-1] for pos in range(2, min(len(self.y), 7)+1)}
        self.after = ''
        if self.px == '':
            for i, (a, b) in enumerate(zip(self.right, self.right[1:]), 2):
                gap = distance(a, b, 'line')
                if gap >= 20:
                    if gap <= 150:
                        self.targets[AFTER_GAP] = b.codes
                        self.after = i
                    break

    def context(self, position, depth):
        n = position - 1 if 2 <= position <= 4 else 1
        return position, self.x[:depth], self.y[:n]


def cuts(rr, inline):
    for row in rr:
        if row.kind != 'line' or row.bad:
            continue
        if not inline and not trans(row):
            continue
        if inline:
            indices = range(2, len(row.sites) - 4)
        else:
            indices = [len(row.sites) - 1]
        for i in indices:
            left = row.sites[max(0, i-2):i+1][::-1]
            right = row.sites[i+1:i+5] if inline else row.next.sites[:12]
            if len(left) < 3 or len(right) < 4:
                continue
            if inline:
                if left[0].seg != right[0].seg:
                    continue
                px = distance(left[0], right[0], 'line')
                label = training(px)
                if label is None:
                    continue
            else:
                px, label = '', int(row.end)
            if any(not m.codes or m.seg != left[0].seg for m in left):
                continue
            for j, site in enumerate(right):
                if not site.codes or site.seg != right[0].seg:
                    right = right[:j]
                    break
            if len(right) >= 4:
                yield Cut(row, left, right, label, px)


class Fit:
    def __init__(self, examples):
        self.counts = [Counter(), Counter()]
        for cut in examples:
            c = self.counts[cut.label]
            for pos, target in cut.targets.items():
                for depth in range(4):
                    key = cut.context(pos, depth)
                    c[key] += 1
                    c[key, target] += 1

    def odds(self, a, b, pos, depth):
        """Conditional odds of the actual assignment versus exchanging the sites."""
        key = a.context(pos, depth)
        assert b.context(pos, depth) == key
        w, e = self.counts
        if not (w[key] and e[key]):
            return 0.
        p = e[key] / (e[key]+w[key])

        def score(t):
            return log2((e[key, t] + 5*p) / (w[key, t] + 5*(1-p)))

        return round(score(a.targets[pos]) - score(b.targets[pos]), 10)


def locations(cut):
    def box(seq):
        return ','.join(str(f(m.box[i] for m in seq))
                        for i, f in enumerate((min, min, max, max)))

    r = cut.row
    return dict(scan=r.s, row=r.n, ink=cut.ink,
                left_ids=' '.join(str(m.ink) for m in reversed(cut.left)),
                right_ids=' '.join(str(m.ink) for m in cut.right),
                left_xyxy=box(cut.left), right_xyxy=box(cut.right),
                row_sites=len(r.sites), x0=r.sites[0].box[0], x1=r.sites[-1].box[2],
                px=cut.px, after_first_gap=cut.after)


def similar(a, b):
    def extent(r):
        x1 = r.sites[-1].box[2]
        return len(r.sites), x1, x1 - r.sites[0].box[0]

    n, x, span = (abs(u - v) for u, v in zip(extent(a.row), extent(b.row)))
    return n <= 5 and max(x, span) <= 100


def common(a, b):
    return next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))


def compare(records, model, inline, scores, locations_by_ink):
    groups = defaultdict(lambda: [[], []])
    for cut in records:
        groups[cut.x[0], cut.y[0]][cut.label].append(cut)
    for ordinary, marked in groups.values():
        for a, b in product(marked, ordinary):
            scan = a.row.s
            split = 'reserve' if scan in RESERVE else 'development'
            depth = common(a.x, b.x)
            prefix = common(a.y, b.y)
            mode = 'inline' if inline else 'line'
            control = 'disjoint' if inline else 'extent'
            flag = a.ids.isdisjoint(b.ids) if inline else similar(a, b)
            tests = [mode]
            if flag:
                tests.append(control)
            if a.tags == b.tags:
                tests.append(mode + '_tags')
            for cut in (a, b):
                if cut.ink not in locations_by_ink:
                    locations_by_ink[cut.ink] = locations(cut)
            pair = dict(split=split, scan=scan, marked=a.ink, ordinary=b.ink,
                        left_equal=depth, right_equal=prefix, **{control: int(flag)},
                        tags_equal=int(a.tags == b.tags))
            for pos in ([2, 3, 4] if inline else [2, 3, 4, 5, 6, 7, AFTER_GAP]):
                use = pos in a.targets and pos in b.targets and (pos > 4 or prefix >= pos-1)
                odds = [model.odds(a, b, pos, k) for k in range(depth+1)] if use else []
                for k in range(4):
                    pair[f'p{pos}_left{k}'] = odds[k] if k < len(odds) else ''
                if not use:
                    continue
                for test in tests:
                    for k in range(1, depth+1):
                        key = split, test, pos, k
                        scores[key][scan].append((a.ink, b.ink, a.targets[pos] == b.targets[pos],
                                                  odds[0], odds[k]))
            yield pair


def summary(group):
    counts = dict(marked=len({r[0] for r in group}), ordinary=len({r[1] for r in group}),
                  pairs=len(group), identical=sum(r[2] for r in group))
    for j, method in [(3, 'opening'), (4, 'both')]:
        v = [row[j] for row in group]
        wins = sum(d > 0 for d in v)
        ties = v.count(0)
        counts[method+'_wins'] = wins
        counts[method+'_ties'] = ties
        counts[method+'_correct'] = (wins + .5*ties) / len(v)
        counts[method+'_bits'] = mean(1-log2(1+2**-d) for d in v)
    return counts


def summarize(scores):
    by_scan, results = [], []
    for key, scans in sorted(scores.items()):
        meta = dict(zip(('split', 'test', 'position', 'left_fixed'), key))
        items = []
        for s, group in sorted(scans.items()):
            v = summary(group)
            items.append(v)
            by_scan.append(dict(meta, scan=s, **v))
        result = dict(meta, scans=len(items))
        for name in items[0]:
            fn = mean if name.endswith(('_correct', '_bits')) else sum
            result[name] = round(fn(r[name] for r in items), 6)
        for method in ('opening', 'both'):
            result[method+'_scans_won'] = sum(r[method+'_correct'] > .5 for r in items)
            result[method+'_scans_lost'] = sum(r[method+'_correct'] < .5 for r in items)
        results.append(result)
    write(OUT/'summary.tsv', results)
    write(OUT/'scans.tsv', by_scan)


def main():
    rs = {s: rr for s, rr in rows(book()).items() if s not in PARTS | {129, 130}}
    lines = {s: list(cuts(rr, False)) for s, rr in rs.items()}
    scores = defaultdict(lambda: defaultdict(list))
    line, inline, places = [], [], {}
    for band in [1, 2, 3, 4, 5, 6, 0]:
        model = Fit(c for s, cc in lines.items() if s not in RESERVE and fold(s) != band for c in cc)
        for s, rr in rs.items():
            if fold(s) == band:
                line.extend(compare(lines[s], model, False, scores, places))
                inline.extend(compare(cuts(rr, True), model, True, scores, places))
    write(OUT/'line.tsv', line)
    write(OUT/'inline.tsv', inline)
    write(OUT/'locations.tsv', sorted(places.values(), key=lambda t: (t['scan'], t['row'], t['ink'])))
    summarize(scores)


if __name__ == '__main__':
    main()

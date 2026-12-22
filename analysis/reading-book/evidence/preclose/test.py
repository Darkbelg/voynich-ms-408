"""From analysis/reading-book run python3 -B -m evidence.preclose.test."""
from collections import Counter, defaultdict
from itertools import product
from math import log2
from pathlib import Path
from statistics import mean

from ..model import (PARTS, RESERVE, Model, book, distance, fold, rows, sample,
                     trans, write)

OUT = Path(__file__).resolve().parent
WINDOWS = dict(pre3=(1, 4), early3=(4, 7), pre2=(1, 3), early2=(4, 6),
               final=(0, 1), five=(0, 5))
METHODS = [*WINDOWS, 'old_five', 'opening', 'shorter']
FILTERS = ['all', 'extent', 'matched', 'tighter', 'noninitial']


def eligible(row):
    tail = row.sites[-7:]
    return (trans(row) and len(row.sites) >= 11 and
            all(a.codes and a.seg == tail[-1].seg for a in tail))


def cut_windows(row):
    if row.kind != 'line' or row.bad:
        return
    for a, b, role, left, right in row.contexts():
        if role == 'wrap' and trans(row):
            kind = 'end' if row.end else 'wrap'
        elif role == 'line' and 20 <= distance(a, b, role) <= 150:
            kind = 'gap'
        else:
            continue
        if len(left) < 4 or len(right) < 3:
            continue
        if any(m.seg != a.seg for m in left[-4:]) or any(m.seg != b.seg for m in right[:3]):
            continue
        window = left[-4:-1] + right[:3]
        if all(x.codes for x in window):
            signature = tuple(x.codes for x in window)
            yield kind, (signature[:3], signature[3:]), a, b


def fit(training):
    ends, totals, motifs = Counter(), Counter(), Counter()
    for rr in training:
        for row in rr:
            if eligible(row):
                totals[row.end] += 1
                for j, site in enumerate(row.sites[:-8:-1]):
                    ends[row.end, j, site.codes] += 1
            for kind, pair, _, _ in cut_windows(row):
                motifs[kind] += 1
                motifs[kind, pair] += 1
                for side, seq in enumerate(pair):
                    motifs[kind, side, seq] += 1
    return ends, totals, motifs


def right(row):
    return row.sites[-1].box[2]


def span(row):
    return right(row) - row.sites[0].box[0]


def score(row, ends, totals, original):
    bits = []
    for j, site in enumerate(row.sites[:-8:-1]):
        p, q = [(ends[y, j, site.codes] + 2) / (totals[y] + 40) for y in (1, 0)]
        bits.append(log2(p / q))
    result = {k: round(sum(bits[i:j]), 10) for k, (i, j) in WINDOWS.items()}
    last, first = original.restart(row.sites[-5:], row.next.sites[:5])
    return dict(result, old_five=round(sum(last), 3), opening=round(sum(first), 3),
                shorter=-span(row))


def vote(a, b):
    return 1 if a > b else 0 if a < b else .5


def locate(row, prefix):
    window = row.sites[-4:-1]
    result = dict(row=row.n, sites=len(row.sites), span=span(row), right=right(row),
                  window_ink=','.join(str(a.ink) for a in window),
                  window_xyxy=' '.join(str(f(a.box[i] for a in window))
                                       for i, f in enumerate([min, min, max, max])),
                  end_ink=row.sites[-1].ink, next_ink=row.next.sites[0].ink)
    return {prefix + '_' + k: v for k, v in result.items()}


def pairs(scan, rr, ends, totals, original, dataset):
    scores = {r: score(r, ends, totals, original) for r in rr if eligible(r)}
    noninitial = {r.next for r in rr if trans(r) and not r.end}
    for a, b in product(scores, repeat=2):
        if not a.end or b.end:
            continue
        n = abs(len(a.sites) - len(b.sites))
        x = abs(right(a) - right(b))
        w = abs(span(a) - span(b))
        extent = n <= 5 and x <= 100
        matched = extent and w <= 100
        flags = dict(all=True, extent=extent, matched=matched,
                     tighter=n <= 2 and max(x, w) <= 50,
                     noninitial=matched and a in noninitial and b in noninitial)
        results = {k: vote(scores[a][k], scores[b][k]) for k in METHODS}
        yield dict(dataset=dataset, scan=scan, **flags, **locate(a, 'end'),
                   **locate(b, 'wrap'), **results)


def internal(scan, rr, motifs, dataset, counts):
    for row in rr:
        for kind, pair, a, b in cut_windows(row):
            if kind != 'gap':
                continue
            counts['gaps'] += 1
            hit = []
            evidence = {}
            for side, seq in enumerate(pair):
                h, w, g = (motifs[k, side, seq] for k in ['end', 'wrap', 'gap'])
                ok = h >= 3 and h / motifs['end'] > 2 * max(w / motifs['wrap'], g / motifs['gap'])
                name = ('closing', 'opening')[side]
                counts[name] += ok
                hit.append(ok)
                evidence[name] = ok
                evidence[name + '_end_wrap_gap'] = f'{h} {w} {g}'
            if any(hit):
                counts['both'] += all(hit)
                yield dict(dataset=dataset, scan=scan, row=row.n, ink=a.ink, next_ink=b.ink,
                           px=distance(a, b, 'line'),
                           **evidence, training_joint_ends=motifs['end', pair],
                           training_end_wrap_gap=' '.join(
                               str(motifs[k]) for k in ('end', 'wrap', 'gap')))


def summarize(records):
    by_scan, summaries = [], []
    for ds, mode in product(['development', 'reserve'], FILTERS):
        groups = defaultdict(list)
        for t in records:
            if t['dataset'] == ds and t[mode]:
                groups[t['scan']].append(t)
        if not groups:
            continue
        values = []
        for scan, group in sorted(groups.items()):
            v = {k: mean(t[k] for t in group) for k in METHODS}
            values.append(v)
            by_scan.append(dict(dataset=ds, mode=mode, scan=scan, pairs=len(group),
                                ends=len({t['end_row'] for t in group}),
                                wraps=len({t['wrap_row'] for t in group}),
                                **{k: round(x, 6) for k, x in v.items()}))
        deltas = [v['pre3'] - v['early3'] for v in values]
        summaries.append(dict(dataset=ds, mode=mode, scans=len(groups),
                              pairs=sum(map(len, groups.values())),
                              **{k: round(mean(v[k] for v in values), 5) for k in METHODS},
                              above_half=sum(v['pre3'] > .5 for v in values),
                              below_half=sum(v['pre3'] < .5 for v in values),
                              gains=sum(x > 0 for x in deltas), losses=sum(x < 0 for x in deltas)))
    write(OUT / 'scans.tsv', by_scan)
    write(OUT / 'summary.tsv', summaries)


def main():
    rs = {s: rr for s, rr in rows(book()).items() if s not in PARTS | {129, 130}}
    baseline = {s: sample(rr) for s, rr in rs.items() if s not in RESERVE}
    records, hits = [], []
    counts = defaultdict(Counter)
    per_scan = []
    for f in [1, 2, 3, 4, 5, 6, 0]:
        dataset = 'development' if f else 'reserve'
        train = [s for s in baseline if fold(s) != f]
        original = Model(baseline[s] for s in train)
        ends, totals, motifs = fit(rs[s] for s in train)
        for s, rr in rs.items():
            if fold(s) == f:
                records.extend(pairs(s, rr, ends, totals, original, dataset))
                c = Counter(gaps=0, closing=0, opening=0, both=0)
                hits.extend(internal(s, rr, motifs, dataset, c))
                if c["gaps"]:
                    # Exploratory check. Uniformly reassign opening hits to gaps on the same scan.
                    c["expected"] = c["closing"] * c["opening"] / c["gaps"]
                    per_scan.append(dict(dataset=dataset, scan=s, **c))
                    counts[dataset].update(c)
    summarize(records)
    write(OUT / 'matched.tsv', [t for t in records if t['matched']])
    write(OUT / 'internal.tsv', [dict(dataset=k, **v) for k, v in counts.items()])
    write(OUT / 'hits.tsv', hits)
    write(OUT / 'gaps.tsv', per_scan)


if __name__ == '__main__':
    main()

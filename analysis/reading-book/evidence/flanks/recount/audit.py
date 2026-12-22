"""Recount the primary two-middle-site test directly from the published reading book."""
import csv
import hashlib
import json
from collections import Counter, defaultdict, deque
from itertools import combinations, groupby, chain
from pathlib import Path
from random import Random
from statistics import mean

HERE = Path(__file__).resolve().parent
BOOK = HERE.parents[2] / "readings.js"
EXCLUDE = {128, 129, 130, 132, 156, 164, 165, 171, 179, 181}
EXTRA = {12, 15, 18, 55, 58, 64, 72, 87, 101, 124}
RESERVE = set(chain.from_iterable(range(lo, hi + 1) for lo, hi in (
    (37, 40), (73, 76), (101, 104), (119, 120), (131, 132),
    (145, 148), (167, 168), (175, 176), (191, 192), (199, 200))))
CLASSES = [''.join('W' if n & b else 'N' for b in (4, 2, 1)) for n in range(8)]


def sample(scan):
    if scan in EXTRA:
        return "extra"
    return "reserve" if scan in RESERVE else "development"


def band(scan):
    assert 3 <= scan <= 206
    return sum(scan > limit for limit in [42, 82, 120, 158, 182])


def extract(page):
    """Keep row edges and split parts. Clear the rolling window at every break."""
    divisions = iter(page['divisions'])
    for row, kind, runs in page['lines']:
        flags = [next(divisions) for _ in runs]
        if kind != 'line' or 'inside' in flags or row in page.get('detachedRows', ()):
            continue
        seen = set()
        for seg, block in groupby(runs, key=lambda x: x[1]):
            window = deque(maxlen=4)
            for run in block:
                for ink, it in groupby(run[5], key=lambda x: x[0]):
                    assert ink not in seen
                    seen.add(ink)
                    parts = list(it)
                    if any(m[4] or m[1] == '?' for m in parts):
                        window.clear()
                        continue
                    codes = tuple(m[1] for m in parts)
                    assert 'G13' not in codes
                    left = min(m[5][0] for m in parts)
                    right = max(m[5][2] for m in parts)
                    window.append((left, right, codes))
                    if len(window) == 4:
                        gaps = [window[i+1][0] - window[i][1] for i in range(3)]
                        if min(gaps) >= -25 and max(gaps) <= 150:
                            widths = ''.join('W' if g >= 20 else 'N' for g in gaps)
                            yield row, widths, tuple(z[2] for z in window)
    assert next(divisions, None) is None


def write(name, records):
    with (HERE / name).open('w', newline='') as f:
        out = csv.DictWriter(f, fieldnames=records[0].keys(), delimiter='\t', lineterminator='\n')
        out.writeheader()
        out.writerows(records)


def interval(scores):
    """Fixed fits, resample entire scans, with equal probability per scan."""
    if len(scores) < 2:
        return dict(low='', high='')
    rng = Random(408)
    n = len(scores)
    draws = sorted(sum(rng.choices(scores, k=n))/n for _ in range(10000))
    return dict(low=round(draws[249], 8), high=round(draws[9749], 8))


def main():
    raw = BOOK.read_bytes()
    print('readings.js sha256', hashlib.sha256(raw).hexdigest())
    pages = json.loads(raw.split(b'=', 1)[1].rstrip(b';\n'))['pages']
    windows = {p['scan']: list(extract(p)) for p in pages if p['scan'] not in EXCLUDE}
    windows = {s: v for s, v in windows.items() if v}
    assert EXTRA <= windows.keys()
    print('Scans', Counter(map(sample, windows)))
    by_band = [Counter() for _ in range(6)]
    for s, v in windows.items():
        if sample(s) == 'development':
            by_band[band(s)].update((widths, seq) for _, widths, seq in v)
    total = sum(by_band, Counter())
    print('Training windows', sum(total.values()), 'by band', [sum(c.values()) for c in by_band])
    records = []
    for s, v in windows.items():
        groups = defaultdict(list)
        counts = Counter()
        for row, widths, (a, b, c, d) in v:
            groups[widths, b, c].append((row, a, d))
            counts[widths] += 1
        skip = by_band[band(s)] if sample(s) == 'development' else Counter()
        results = defaultdict(Counter)
        for (widths, b, c), entries in groups.items():
            def weight(a, d):
                key = (widths, (a, b, c, d))
                return 2 * (total[key] - skip[key]) + 1
            for (r, a, d), (t, e, h) in combinations(entries, 2):
                if r == t or a == e or d == h:
                    continue
                actual = weight(a, d) * weight(e, h)
                crossed = weight(a, h) * weight(e, d)
                results[widths][(actual > crossed) - (actual < crossed)] += 1
                if actual == crossed == 1:
                    results[widths]['unseen'] += 1
        for widths in CLASSES:
            tally = results[widths]
            n = sum(tally[i] for i in (-1, 0, 1))
            records.append(dict(sample=sample(s), scan=s, widths=widths, windows=counts[widths],
                                pairs=n, win=tally[1], tie=tally[0], loss=tally[-1],
                                all_unseen=tally['unseen'], score=(tally[1]+0.5*tally[0])/n if n else ''))
    write('scans.tsv', records)
    summaries, contrasts = [], []
    for group in ('development', 'reserve', 'extra'):
        paired = {r['scan']: r['score'] for r in records
                  if r['sample'] == group and r['pairs'] and r['widths'] == 'NNN'}
        for widths in CLASSES:
            rows = [r for r in records if r['sample'] == group and r['widths'] == widths]
            scores = [r['score'] for r in rows if r['pairs']]
            sums = {k: sum(r[k] for r in rows) for k in ('windows', 'pairs', 'win', 'tie', 'loss', 'all_unseen')}
            summary = dict(sample=group, widths=widths, scans=len(scores), **sums,
                           scan_mean=round(mean(scores), 8) if scores else '', **interval(scores))
            print(*summary.values())
            summaries.append(summary)
            if widths in ('NNW', 'NWN', 'WNN', 'WNW'):
                diffs = [paired[r['scan']] - r['score'] for r in rows
                         if r['pairs'] and r['scan'] in paired]
                contrasts.append(dict(sample=group, contrast='NNN minus ' + widths, scans=len(diffs),
                                      difference=round(mean(diffs), 8), **interval(diffs)))
    write('results.tsv', summaries)
    write('contrasts.tsv', contrasts)


if __name__ == '__main__':
    main()

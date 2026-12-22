"""Recount missing second locations from the exported book, independently of model code."""
import csv
import json
from itertools import groupby
from pathlib import Path

HERE = Path(__file__).resolve().parent
RESERVE = {n for a, b in [(37, 40), (73, 76), (101, 104), (119, 120), (131, 132),
                          (145, 148), (167, 168), (175, 176), (191, 192), (199, 200)]
           for n in range(a, b + 1)}
EXCLUDE = {128, 132, 156, 164, 165, 171, 179, 181, 129, 130}


def fragments(page):
    divisions = iter(page['divisions'])
    for line, kind, runs in page['lines']:
        cuts = [next(divisions) for _ in runs]
        if kind != 'line' or 'inside' in cuts:
            continue
        for segment, words in groupby(runs, key=lambda w: w[1]):
            # The book already expands G13 and merges aliases. Retain all parts
            # in one physical location, ignore variant labels, never skip a site.
            marks = (m for w in words for m in w[5])
            sites = {}
            bounds = {}
            for ink, parts in groupby(marks, key=lambda m: m[0]):
                assert ink not in sites
                parts = list(parts)
                bounds[ink] = min(m[5][0] for m in parts), max(m[5][2] for m in parts)
                codes = tuple('?' if m[4] else m[1] for m in parts)
                assert 'G13' not in codes
                sites[ink] = () if '?' in codes else codes
            yield line, segment, list(sites.items()), bounds
    assert next(divisions, None) is None


def windows(pages):
    for pg in pages:
        scan = pg['scan']
        if scan in EXCLUDE:
            continue
        for line, segment, sites, _ in fragments(pg):
            for i in range(len(sites) - 3):
                (_, a), (ink, b), (_, c), (_, d) = sites[i:i+4]
                if a and c and d and c[0] == 'G87' and d[0] == 'G3':
                    yield scan, line, segment, ink, a[-1], b


def check_widths(pages, eligible, missing):
    """Reconstruct spans from target flanks and count all possible assigned widths."""
    examples = []
    spans = {}
    targets = {(r[0], r[3]) for r in missing}
    for pg in pages:
        scan = pg['scan']
        sample = 'reserve' if scan in RESERVE else 'development'
        for _, _, sites, bounds in fragments(pg):
            for i, (left, a) in enumerate(sites):
                if not a or a[-1] != 'G75':
                    continue
                for j in range(i + 1, min(i + 5, len(sites) - 1)):
                    (right, c), (_, d) = sites[j:j+2]
                    if not (c and d and c[0] == 'G87' and d[0] == 'G3'):
                        continue
                    middle = [codes for _, codes in sites[i+1:j]]
                    span = bounds[right][0] - bounds[left][1]
                    if len(middle) == 1 and (scan, sites[i+1][0]) in targets:
                        spans[sites[i+1][0]] = span
                    if scan not in eligible or not all(middle):
                        continue
                    if not middle:
                        category = 'empty'
                    elif len(middle) > 1:
                        category = 'several'
                    else:
                        category = 'G1' if middle == [('G1',)] else 'one_other'
                    examples.append((sample, span, category))
    assert len(spans) == len(targets)
    observed = {}
    for ink, span in spans.items():
        for sample in ['development', 'reserve']:
            counts = dict.fromkeys(['empty', 'G1', 'one_other', 'several'], 0)
            for split, width, category in examples:
                if split == sample and abs(span - width) <= 8:
                    counts[category] += 1
            observed[ink, span, sample] = counts
    with (HERE.parent / 'completion/widths.tsv').open(encoding='utf-8') as f:
        expected = {}
        for row in csv.DictReader(f, delimiter='\t'):
            key = int(row.pop('ink')), int(row.pop('span')), row.pop('sample')
            assert key not in expected
            expected[key] = {k: int(v) for k, v in row.items()}
    assert observed == expected, observed
    print(f'Confirmed {len(observed)} width rows for spans {list(spans.values())}.')


def main():
    source = (HERE.parents[1] / 'readings.js').read_text(encoding='utf-8')
    pages = json.loads(source.removeprefix('const manuscript=').strip().removesuffix(';'))['pages']
    rows = list(windows(pages))
    missing = [r for r in rows if r[4] == 'G75' and not r[5]]
    targets = {r[0] for r in missing}
    eligible = {p['scan'] for p in pages} - targets - EXCLUDE
    check_widths(pages, eligible, missing)
    with (HERE / 'missing.tsv').open('w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f, delimiter='\t', lineterminator='\n')
        writer.writerow(['sample', 'last_part_first', 'singleton_G1', 'other_assigned',
                         'unresolved', 'G1_per_assigned', 'unresolved_scan_line_fragment_ink'])
        writer.writerow(['targets_only', 'G75', '', '', len(missing), '',
                         ' '.join(':'.join(map(str, r[:4])) for r in missing)])
        for name, scans in [('development', eligible - RESERVE),
                            ('reserve', eligible & RESERVE), ('pooled', eligible)]:
            for condition in ['G75', 'any', 'except_G75']:
                subset = [r for r in rows if r[0] in scans and
                          (condition == 'any' or (r[4] == 'G75') == (condition == 'G75'))]
                g1 = sum(r[5] == ('G1',) for r in subset)
                opened = [':'.join(map(str, r[:4])) for r in subset if not r[5]]
                known = len(subset) - len(opened)
                writer.writerow([name, condition, g1, known - g1, len(opened),
                                 f'{g1 / known:.6f}' if known else '', ' '.join(opened)])


if __name__ == '__main__':
    main()

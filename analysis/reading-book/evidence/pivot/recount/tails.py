"""Recount adjacent gaps and successors by physical site in the published book."""
import csv
import json
from collections import Counter
from itertools import groupby
from pathlib import Path

PIVOT = Path(__file__).resolve().parents[1]
BOOK = PIVOT.parents[1]
EXTRA = {128, 129, 130, 132, 156, 164, 165, 171, 179, 181}
NEXT = ('G64', 'G75', 'G87', 'G63')


def windows(page):
    offset = 0
    for number, kind, runs in page['lines']:
        flags = page['divisions'][offset:offset + len(runs)]
        offset += len(runs)
        if (kind != 'line' or 'inside' in flags
                or number in page.get('detachedRows', [])):
            continue
        for _, piece in groupby(runs, key=lambda run: run[1]):
            # Ignore all run boundaries within a segment. Preserve aliases as
            # one site and collect all parts (including G13 expansions) by ID.
            marks = (mark for run in piece for mark in run[5])
            sites = []
            for _, parts in groupby(marks, key=lambda mark: mark[0]):
                parts = list(parts)
                if any(m[1] == '?' or m[4] for m in parts):
                    sites.clear()
                    continue
                code = parts[0][1] if len(parts) == 1 else None
                sites.append((code, min(m[5][0] for m in parts), max(m[5][2] for m in parts)))
                if len(sites) >= 7:
                    yield sites[-7:]
    assert offset == len(page['divisions'])


def main():
    with (PIVOT / 'sources.tsv').open() as f:
        skip = EXTRA | {int(row['order']) for row in csv.DictReader(f, delimiter='\t')}
    js = (BOOK / 'readings.js').read_text()
    pages = json.loads(js.removeprefix('const manuscript=').strip().removesuffix(';'))['pages']
    counts = {(group, prev): Counter() for prev in ('all', 'G75') for group in ('exact', 'other')}
    for page in pages:
        if page['scan'] in skip:
            continue
        for w in windows(page):
            codes = [s[0] for s in w]
            if codes[4:6] != ['G296', 'G296']:
                continue
            group = 'exact' if codes[1:4] == ['G1', 'G87', 'G3'] else 'other'
            for prev in ('all', 'G75') if codes[0] == 'G75' else ('all',):
                c = counts[group, prev]
                c['n'] += 1
                c['after'] += w[6][1] - w[5][2] >= 20
                c['before'] += w[1][1] - w[0][2] >= 20
                c[codes[6]] += 1
    fields = ('n', 'after', 'before', *NEXT)
    print('middle', 'preceding', *fields, 'any_of_four', sep='\t')
    for key, c in counts.items():
        print(*key, *(c[k] for k in fields), sum(c[k] for k in NEXT), sep='\t')


if __name__ == '__main__':
    main()

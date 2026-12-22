"""Reproduce the two layout checks and the f13v comparison, without local edits."""
import csv
from collections import Counter
import json
from itertools import groupby
from pathlib import Path

HERE = Path(__file__).resolve().parent
pages = json.loads((HERE/'readings.js').read_text().removeprefix('const manuscript=').rstrip(';\n'))['pages']


def compare_starts():
    observations = {}
    for path in sorted((HERE.parent/'blocks/readers').glob('context-?.tsv')):
        with path.open() as f:
            for r in csv.DictReader(f, delimiter='\t'):
                key = int(r['scan']), int(r['row'])
                assert key not in observations
                observations[key] = r['sure']
    counts = Counter()
    with (HERE.parent/'sentences/endings.tsv').open() as f:
        for r in csv.DictReader(f, delimiter='\t'):
            scan = int(r['scan'])
            if scan not in {s for s, _ in observations}:
                continue
            start = observations.get((scan, int(r['next_row'])), 'unlisted')
            selected = r['row'] in pages[scan-1].get('stops', {})
            counts['selected' if selected else 'other', start] += 1
    print('Compared with six whole-page readings', dict(counts))


def repeated_group():
    # Use the actual five positions at the end of f13v line 5, pooling variants.
    sample = pages[25]['lines'][4][2][-1][5]
    assert [m[0] for m in sample] == [26005005] + [26005006]*4
    pattern = [m[1] for m in sample]
    assert pattern == ['G64','G57','G8','G8','G9']
    counts = Counter()
    for page in pages:
        scan = page['scan']
        # Other early leaves, excluding f1r and both sides of f13.
        if not (5 <= scan <= 113) or scan in (25, 26):
            continue
        for _, kind, runs in page['lines']:
            if kind != 'line':
                continue
            for _, frag in groupby(runs, key=lambda r:r[1]):
                items = [(m,r[0]) for r in frag for m in r[5]]
                # Require a neighbour on either side. An edge cannot supply a gap.
                for i in range(1,len(items)-len(pattern)):
                    j = i + len(pattern)
                    window = items[i:j]
                    if [m[1] for m,_ in window] != pattern or any(m[4] for m,_ in window):
                        continue
                    if any(items[t][0][5][0]-items[t-1][0][5][2]>150 for t in range(i,j+1)):
                        continue
                    if len({run for _,run in window}) > 1:
                        counts['split inside'] += 1
                        continue
                    left = items[i-1][1] != items[i][1]
                    right = items[j-1][1] != items[j][1]
                    counts[{(True,True):'both',(False,True):'right only',
                            (True,False):'left only',(False,False):'neither'}[left,right]] += 1
    print('f13v sequence between neighbours on other early leaves', counts.total(), dict(counts))


if __name__ == '__main__':
    compare_starts()
    repeated_group()

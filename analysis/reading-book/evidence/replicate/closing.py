"""Exploratory equal-scan comparisons from saved, rounded scores only."""
from collections import defaultdict
from csv import DictReader
from itertools import product
from json import loads
from pathlib import Path
from statistics import mean

book = Path(__file__).resolve().parents[2]
exclude = {128,132,156,164,165,171,179,181,129,130}
data = loads((book/'readings.js').read_text().removeprefix('const manuscript=').strip().removesuffix(';'))
ends, initial = {}, {}
for page in data['pages']:
    scan = page['scan']
    if scan in exclude: continue
    for row, kind, runs in page['lines']:
        if kind != 'line': continue
        physical = defaultdict(list)
        for run in runs:
            for part in run[5]:
                physical[part[0]].append(part)
        first = next(iter(physical))
        last = next(reversed(physical))
        assert (scan,first) not in initial
        parts = physical[first]
        initial[scan,first] = parts[0][1] if all(p[1] != '?' and not p[4] for p in parts) else None
        ends[scan,row] = (last, max(p[5][2] for p in physical[last]), len(physical))

def win(a,b):
    return (a>b) + 0.5*(a==b)

for sample in ['reserve','development']:
    by_scan = defaultdict(lambda: [[],[]])
    with (book/'evidence'/f'{sample}-transitions.tsv').open() as source:
        for record in DictReader(source,delimiter='\t'):
            scan = int(record['scan'])
            if scan in exclude: continue
            ink,x,length = ends[scan,int(record['row'])]
            assert ink == int(record['ink'])
            first = initial[scan,int(record['next_ink'])]
            by_scan[scan][int(record['entry'])].append((float(record['end_bits']),float(record['start_bits']),first,x,length))
    results = {name: defaultdict(list) for name in ('all','same base','geometry')}
    for scan,(wraps,entries) in by_scan.items():
        for entry,wrap in product(entries,wraps):
            pair = win(entry[0],wrap[0]),win(entry[1],wrap[1])
            results['all'][scan].append(pair)
            if entry[2] is not None and entry[2]==wrap[2]:
                results['same base'][scan].append(pair)
            if abs(entry[3]-wrap[3])<=100 and abs(entry[4]-wrap[4])<=5:
                results['geometry'][scan].append(pair)
    for name,pages in results.items():
        scores = [mean(mean(p[i] for p in group) for group in pages.values()) for i in [0,1]]
        print(sample,name, 'pairs',sum(map(len,pages.values())), 'scans',len(pages), 'end, start', *scores)

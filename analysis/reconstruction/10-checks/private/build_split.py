"""Reconstruct the public CSV on stdout from four local metadata files."""
import csv, re, sys
from pathlib import Path
from collections import defaultdict
root = Path(__file__).resolve().parents[4]
def rows(name):
    with (root/name).open(newline='') as f:
        yield from csv.DictReader(f)

scans = list(rows('index.csv'))
assert [int(r['order']) for r in scans] == list(range(1,214))
for key in ('sha256','image_id','file'):
    assert len({r[key] for r in scans}) == 213
links = {s:{s} for s in range(1,214)}
def join(group):
    merged = set.union(*(links[s] for s in group))
    for s in merged:
        links[s] = merged
leaves = defaultdict(set)
panels = list(rows('inventory/panels.csv'))
assert {int(r['scan']) for r in panels} == set(links)
for r in panels:
    s = int(r['scan'])
    assert scans[s-1]['image_id'] == r['image_id']
    if 3 <= s <= 206:
        leaves[int(re.match(r'(\d+)[rv]', r['panel'])[1])].add(s)
for group in leaves.values():
    join(group)
for a,b in [(1,4),(99,102),(121,124),(153,166),(167,172),(177,184),(207,213)]:
    join(range(a,b+1))
prior = set()
for file in ('pilot','reserve'):
    for r in rows('analysis/ink-pilot/'+file+'.csv'):
        s = int(r['scan'])
        assert s in leaves[int(re.match(r'(\d+)',r['folio_or_panel'])[1])]
        prior.update(links[s])
from hashlib import sha256
test = set()
for lo,hi,k in [(1,60,4),(61,104,3),(105,134,2),(135,158,2),(159,182,1),(183,213,2)]:
    pool = sorted(f for f,g in leaves.items() if lo <= min(g) and max(g) <= hi
                  and g == links[min(g)] and len(g)==2 and g.isdisjoint(prior))
    n = len(pool)
    print(lo, n, pool, file=sys.stderr)
    for i in range(k):
        segment = pool[i*n//k:(i+1)*n//k]
        winner = min(segment,key=lambda f:sha256(f'MS408-blind-v1:{f}'.encode()).digest())
        test.update(leaves[winner])
assert len(test)==28 and not test & prior
out = csv.writer(sys.stdout,lineterminator='\n')
out.writerow(('scan','group','split'))
for s,g in links.items():
    assert not g & test or g <= test
    out.writerow((s, f'G{min(g):03d}', 'test' if s in test else 'development'))

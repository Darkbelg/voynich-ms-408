"""Cross-check only after the standalone calculation. Run as a module under reading-book."""
import csv
from collections import defaultdict

from ...distances.find import valid
from ...model import PARTS, book, fold
from .audit import EXCLUDE, EXTRA, HERE, band, extract, sample

pages = book()
assert EXCLUDE == PARTS | {129, 130}
reference = defaultdict(list)
for _, s, p, row in valid(pages):
    for i in range(len(row.sites) - 3):
        sites = row.sites[i:i+4]
        if len({x.seg for x in sites}) != 1 or not all(x.codes for x in sites):
            continue
        gaps = [y.box[0] - x.box[2] for x, y in zip(sites, sites[1:])]
        if all(-25 <= n <= 150 for n in gaps):
            widths = ''.join('NW'[n >= 20] for n in gaps)
            codes = tuple(tuple('G' + str(k) for k in a.codes) for a in sites)
            reference[s].append((row.n, widths, codes))
for p in pages:
    s = p['scan']
    ours = [] if s in EXCLUDE else list(extract(p))
    assert reference[s] == ours, s
    if ours:
        if s in EXTRA:
            assert sample(s) == 'extra'
        elif fold(s) == 0:
            assert sample(s) == 'reserve'
        else:
            assert sample(s) == 'development' and band(s) + 1 == fold(s)

with (HERE / 'scans.tsv').open() as f:
    for r in csv.DictReader(f, delimiter='\t'):
        assert int(r['windows']) == sum(w == r['widths'] for _, w, _ in reference[int(r['scan'])])
        assert int(r['pairs']) == sum(int(r[x]) for x in ('win', 'tie', 'loss'))
        assert int(r['all_unseen']) <= int(r['tie'])
print('All', sum(map(len, reference.values())), 'windows matched in order, and all sample assignments matched.')

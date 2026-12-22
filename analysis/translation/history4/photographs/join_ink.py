"""Locate independent observations by box overlap, retaining all alternatives."""
import csv
from hashlib import sha256
from io import StringIO
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
CURRENT = HERE.parents[2] / 'dictionary/10-review/visual/symbols/current/locations.tsv'

def area(box):
    x, y, a, b = box
    return max(a-x, 0) * max(b-y, 0)

def iou(first, second):
    common = area([f(a,b) for a,b,f in zip(first, second, [max,max,min,min])])
    return common / (area(first) + area(second) - common)

for base in ('choices','ink'):
    expected, name = (HERE / (base + '.sha256')).read_text().split()
    assert sha256((HERE / name).read_bytes()).hexdigest() == expected
with (HERE / 'ink.tsv').open() as f:
    readings = list(csv.DictReader(f, delimiter='\t'))
scans = {r['scan']: [] for r in readings}
fields = ['ink','aliases','part','box']
with CURRENT.open() as f:
    for row in csv.DictReader(f, delimiter='\t'):
        if row['scan'] in scans and row['box']:
            scans[row['scan']].append((tuple(map(int, row['box'].split())),
                                       {key:row[key] for key in fields}))

result = StringIO()
writer = csv.DictWriter(result, list(readings[0]) + fields, delimiter='\t', lineterminator='\n')
writer.writeheader()
linked = []
for r in readings:
    measured = [int(r[key]) for key in ('x0','y0','x1','y1')]
    scores = [(iou(measured, box), loc) for box,loc in scans[r['scan']]]
    scores.sort(key=lambda pair: pair[0], reverse=True)
    score, best = scores[0]
    assert score > 0 and score > scores[1][0], (r, scores[:2])
    writer.writerow({**r, **best})
    linked.append(int(best['ink']))
expected = [n+i for n,size in ((164102001,5), (181120001,5), (177115001,6), (181119001,7))
            for i in range(size)] + [181119007]*3
assert linked == expected and len(set(linked)) == 23
out = HERE / 'ink-linked.tsv'
if '--check' in sys.argv:
    assert result.getvalue() == out.read_text()
else:
    out.write_text(result.getvalue())

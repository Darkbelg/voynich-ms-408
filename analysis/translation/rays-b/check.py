"""Reproduce the book crosswalk without touching the frozen independent observations."""
import csv
from collections import defaultdict, Counter
from hashlib import sha256
from pathlib import Path
import math
import sys
import re
import io

here = Path(__file__).resolve().parent
repo = here.parents[2]
current = repo / 'analysis/dictionary/10-review/visual/symbols/current'

def rows(path):
    with path.open(encoding='utf-8', newline='') as f:
        yield from csv.DictReader(f, delimiter='\t')

for ledger in ('first.sha256','sources.sha256'):
    for line in (here / ledger).read_text().splitlines():
        expected, file = line.split('  ',1)
        assert sha256((here / file).read_bytes()).hexdigest() == expected, file
sectors = dict(zip(['NW','NE','E','SE','SW','W'],range(125,131)))
ids = defaultdict(list)
for row in rows(current/'locations.tsv'):
    if row['scan'] != '126':
        continue
    l,t,r,b = map(int,row['box'].split())
    if math.hypot((l+r)/2-4067,(t+b)/2-1723) < 246:
        ids[int(row['segment'])].append(row)
assert set(ids)==set(sectors.values())
word = {r['word']:r for r in rows(current/'words.tsv') if r['scan']=='126'}
held = {r['ink']:r for r in rows(current/'held.tsv') if r['scan']=='126'}
key = {r['code'] for r in rows(current/'key.tsv')}
first = defaultdict(list)
for r in rows(here/'first.tsv'):
    first[r['sector']].append(r)
result = io.StringIO()
writer = csv.writer(result,delimiter='\t',lineterminator='\n')
writer.writerow(['sector','lead','alternative','comparison',*ids[125][0],
                 'in_held','run_box','rotation','before','after','run_status','original_group'])
counts = Counter()
for sector, segment in sectors.items():
    for reading,location in zip(first[sector],ids[segment],strict=True):
        x,y = int(reading['x_approx']),int(reading['y_approx'])
        l,t,r,b = map(int,location['box'].split())
        assert l<=x<=r and t<=y<=b
        code = location['code']
        assert code in key or location['status']=='open'
        lead = reading['lead']
        agreement = 'open' if not code else 'same family' if lead.rstrip('abu')==code else 'different'
        counts[agreement]+=1
        run = word[location['word']]
        writer.writerow([sector,lead,reading['alternative'],agreement,*location.values(),
                         int(location['ink'] in held),*(run[k] for k in ('box','rotation','before','after','status','original_group'))])
if '--write' in sys.argv:
    (here/'crosswalk.tsv').write_text(result.getvalue())
assert (here/'crosswalk.tsv').read_text() == result.getvalue()
arches = list(rows(here/'divisions.tsv'))
assert len(arches)==58
assert sum(r['internal_marks']=='yes' for r in arches)==29
rays = [int(r['arch']) for r in arches if r['ray_at_inner_edge_strip_x']]
steps = [b-a for a,b in zip(rays,rays[1:]+[rays[0]+58])]
print(counts, 'arch steps',steps)

for report in ('first.md', 'README.md'):
    for link in re.findall(r'\]\(([^)#]+)', (here/report).read_text()):
        if not link.startswith('https://'):
            assert (here / link).exists(), link


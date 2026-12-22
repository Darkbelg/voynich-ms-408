"""Align frozen position calls and record current book references. No edits to book."""
from pathlib import Path
import csv
import hashlib

dest = Path(__file__).resolve().parent
cur = dest.parents[1] / 'dictionary/10-review/visual/symbols/current'
for item in (dest/'freeze.sha256').read_text().splitlines():
    sha,name = item.split()
    assert hashlib.sha256((dest/name).read_bytes()).hexdigest() == sha
def read(path):
    with path.open() as f:
        yield from csv.DictReader(f, delimiter='\t')
starts = dict(A=179101001,B=179102004,C=179103001,
              D=178010001,E=178010006,F=178010010,G=178010012)
observed = {str(starts[row['section']]+int(row['position'])-1): row
            for row in read(dest/'ink.tsv')}
words = {r['word']:r for r in read(cur/'words.tsv') if r['scan'] in {'178','179'}}
held = {r['ink'] for r in read(cur/'held.tsv') if r['scan'] in {'178','179'}}
key = {r['code'] for r in read(cur/'key.tsv')}
seen = set()
with (dest/'comparison.tsv').open('w') as f:
    fields = ['ink','word','aliases','part','box','code','variant','slants','return_variant','contact','tentative','panels','status','note']
    w = csv.writer(f, delimiter='\t',lineterminator='\n')
    w.writerow(['independent_position','independent_group','confidence','comparison']+fields+['run_status','in_held'])
    for row in read(cur/'locations.tsv'):
        if row['scan'] not in {'178','179'}:
            continue
        x,y,X,Y = map(int,row['box'].split())
        if row['scan']=='178' and x<3789 and X>3186 and y<1749 and Y>1064:
            raise ValueError(f'Book entry in recto window {row["ink"]}')
        ink = row['ink']
        obs = observed.get(ink)
        if obs:
            seen.add(ink)
            group = obs['group']
            cmp = 'same base' if row['code']==group.rstrip('u') else 'different base'
            assert row['code'] in key
            assert ink in words[row['word']]['ink'].split()
            own=[obs['section']+obs['position'],group,obs['confidence'],cmp]
        elif row['scan']=='179' and y<1180 and x>100:
            own=['','','','context']
        else:
            continue
        w.writerow(own+[row[k] for k in fields]+[words[row['word']]['status'],int(ink in held)])
assert seen==set(observed)

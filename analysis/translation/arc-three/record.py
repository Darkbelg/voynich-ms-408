import csv
import hashlib
from pathlib import Path

here = Path(__file__).resolve().parent
root = here.parents[2]
review = root / 'analysis/dictionary/10-review'
current = review / 'visual/symbols/current'
scans = {'127','132'}

def rows(path):
    with open(path, newline='') as f:
        yield from csv.DictReader(f, delimiter=',' if path.suffix=='.csv' else '\t')

def save(name, table):
    with open(here / name, 'w', newline='') as f:
        output = csv.DictWriter(f, fieldnames=table[0], delimiter='\t', lineterminator='\n')
        output.writeheader()
        output.writerows(table)

index = {r['order']:r for r in rows(root / 'index.csv')}
sources = []
for r in rows(review / 'corpus/sources.csv'):
    if r['order'] not in scans: continue
    assert index[r['order']].items() <= r.items()
    with open(root / r['file'], 'rb') as f:
        assert hashlib.file_digest(f, 'sha256').hexdigest() == r['sha256']
    sources.append(dict(r, file='../../../'+r['file']))
assert len(sources) == 2
save('sources.tsv', sources)
words = {r['word']:r for r in rows(current / 'words.tsv') if r['scan'] in scans}
held = {r['ink'] for r in rows(current / 'held.tsv')}
key = {r['code'] for r in rows(current / 'key.tsv')}
book = {}
for r in rows(current / 'locations.tsv'):
    if r['scan'] not in scans: continue
    w = words[r['word']]
    assert r['code'] in key or not r['code']
    book[r['ink']] = dict(r, held=int(r['ink'] in held), before_word=w['before'], after_word=w['after'], rotation=w['rotation'])
numbers = [*range(127027012,127027016),*range(127028001,127028012),132029005,132029006,132029006,*range(132030001,132030009)]
first = list(rows(here / 'first.tsv'))
paired = []
for i,(r, ink) in enumerate(zip(first, numbers, strict=True),1):
    q = book[str(ink)]
    assert r['scan']==q['scan']
    paired.append(dict(first_row=i+1, **{**r,**q}))
save('paired.tsv', paired)

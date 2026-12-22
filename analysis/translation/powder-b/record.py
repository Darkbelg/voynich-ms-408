import csv
import hashlib
from pathlib import Path

here = Path(__file__).resolve().parent
root = here.parents[2]
review = root / 'analysis/dictionary/10-review'
current = review / 'visual/symbols/current'

def rows(path):
    with open(path, newline='') as f:
        yield from csv.DictReader(f, delimiter=',' if path.suffix=='.csv' else '\t')

def save(name, table):
    with open(here / name, 'w', newline='') as f:
        output = csv.DictWriter(f, fieldnames=table[0], delimiter='\t', lineterminator='\n')
        output.writeheader()
        output.writerows(table)

index = next(r for r in rows(root / 'index.csv') if r['order']=='196')
source = next(r for r in rows(review / 'corpus/sources.csv') if r['order']=='196')
assert index.items() <= source.items()
with open(root / source['file'], 'rb') as f:
    assert hashlib.file_digest(f, 'sha256').hexdigest() == source['sha256']
save('source.tsv', [dict(source, file='../../../'+source['file'])])
words = {r['word']:r for r in rows(current / 'words.tsv') if r['scan']=='196'}
held = {r['ink'] for r in rows(current / 'held.tsv')}
key = {r['code'] for r in rows(current / 'key.tsv')}
book = {}
for r in rows(current / 'locations.tsv'):
    if r['scan'] != '196': continue
    x, y, x2, y2 = map(int, r['box'].split())
    if x > 2350 or x2 < 1030 or y > 2640 or y2 < 2485: continue
    w = words[r['word']]
    assert r['code'] in key or not r['code']
    book[r['ink']] = dict(r, held=int(r['ink'] in held), before_word=w['before'], after_word=w['after'])
save('context.tsv', list(book.values()))
# These two early visual readings fall into the same box. Preserve both.
numbers = [*range(196042012,196042020),*range(196042019,196042043)]
first = list(rows(here / 'first.tsv'))
assert len(numbers)==len(first)
paired = []
for r, ink in zip(first, numbers, strict=True):
    b = book[str(ink)]
    a, c = map(int, r['x'].split('–'))
    x, y, x2, y2 = map(int, b['box'].split())
    assert a < x2 and c > x
    paired.append(dict(r, **b))
save('paired.tsv', paired)

import csv
import hashlib
from pathlib import Path

here = Path(__file__).resolve().parent
root = here.parents[2]
review = root / 'analysis/dictionary/10-review'
current = review / 'visual/symbols/current'
windows = {'183':(1100,638,1900,795), '199':(633,603,1350,735)}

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
    if r['order'] not in windows: continue
    assert index[r['order']].items() <= r.items()
    with open(root / r['file'], 'rb') as f:
        assert hashlib.file_digest(f, 'sha256').hexdigest() == r['sha256']
    sources.append(dict(r, file='../../../'+r['file']))
assert len(sources) == 2
save('sources.tsv', sources)
words = {r['word']:r for r in rows(current / 'words.tsv') if r['scan'] in windows}
held = {r['ink'] for r in rows(current / 'held.tsv')}
key = {r['code'] for r in rows(current / 'key.tsv')}
book = {}
for r in rows(current / 'locations.tsv'):
    if r['scan'] not in windows: continue
    x, y, x2, y2 = map(int, r['box'].split())
    a,b,c,d = windows[r['scan']]
    if x > c or x2 < a or y > d or y2 < b: continue
    w = words[r['word']]
    assert r['code'] in key or not r['code']
    book[r['ink']] = dict(r, held=int(r['ink'] in held), before_word=w['before'], after_word=w['after'])
save('context.tsv', list(book.values()))
# One initial composite corresponds to four book locations.
numbers = [*range(199009014,199009017),range(199009017,199009021),*range(199009021,199009031),*range(183010019,183010040)]
first = list(rows(here / 'first.tsv'))
paired = []
for i,(r, ids) in enumerate(zip(first, numbers, strict=True),1):
    for ink in (ids if isinstance(ids,range) else [ids]):
        q = book[str(ink)]
        a, c = map(int, r['x'].split('–'))
        x, y, x2, y2 = map(int, q['box'].split())
        assert a < x2 and c > x and r['scan']==q['scan']
        paired.append(dict(first_row=i+1, **{**r,**q}))
assert len({r['ink'] for r in paired}) == len(paired) == 38
assert not any(r['held'] for r in paired)
save('paired.tsv', paired)

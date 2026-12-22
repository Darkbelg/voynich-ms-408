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

index = next(r for r in rows(root / 'index.csv') if r['order']=='178')
source = next(r for r in rows(review / 'corpus/sources.csv') if r['order']=='178')
assert index.items() <= source.items()
with open(root / source['file'], 'rb') as f:
    assert hashlib.file_digest(f, 'sha256').hexdigest() == source['sha256']
save('source.tsv', [dict(source, file='../../../'+source['file'])])
words = {r['word']:r for r in rows(current / 'words.tsv') if r['scan']=='178'}
held = {r['ink'] for r in rows(current / 'held.tsv')}
key = {r['code'] for r in rows(current / 'key.tsv')}
book = {}
for r in rows(current / 'locations.tsv'):
    if r['scan'] != '178': continue
    x, y, x2, y2 = map(int, r['box'].split())
    if x > 5510 or x2 < 4500 or y > 2562 or y2 < 1750: continue
    w = words[r['word']]
    assert r['code'] in key or not r['code']
    book[r['ink']] = dict(r, held=int(r['ink'] in held), before_word=w['before'], after_word=w['after'])
save('context.tsv', list(book.values()))
# Map observed groups by their extent. Do not equate group lengths or positions when observations differ.
spans = {
    'L1':(16, 27,32,37,43,48), 'L2':(17,29,31,34,37,41,43,45,46,48),
    'L3':(18,36,38,39,41,42,47,51,54), 'L4':(19,37,39,42,45),
    'U1':(10,34,37,41,42,43,48,53), 'U2':(11,35,36,40,42,47,53,57),
    'U3':(12,34,37,43,45,49,51,56), 'U4':(13,33,36,42,44,47,50),
    'U5':(14,29,31,35,40,43,46,48,49)
}
first = list(rows(here / 'first.tsv'))
paired = []
for name,(segment,start,*ends) in spans.items():
    relevant = [(i, f) for i,f in enumerate(first,2) if f['row']==name]
    for (i,f),end in zip(relevant,ends,strict=True):
        for j in range(start, end+1):
            ink = 178000000 + 1000*segment + j
            q = book[str(ink)]
            paired.append(dict(first_row=i, row=name, first_x=f['x'], **q))
        start=end+1
assert len(set(r['ink'] for r in paired)) == len(paired)
save('paired.tsv',paired)
print(len(paired), [r['ink'] for r in paired if r['held']])

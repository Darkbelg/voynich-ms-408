"""Reconcile the frozen visual notes with the shared book export. No changes to the book."""
from csv import DictReader, DictWriter
from pathlib import Path
import hashlib
import re
import sys

here = Path(__file__).resolve().parent
current = here.parent.parent / 'dictionary/10-review/visual/symbols/current'
ranges = [(180121001,180121009), (180036001,180036004), (180036010,180036010),
          (180037007,180037016), (139023005,139023021), (140003008,140003025),
          (142007015,142007031)]
wanted = {str(n) for a,b in ranges for n in range(a,b+1)}

def read(path):
    with path.open(encoding='utf-8', newline='') as f:
        yield from DictReader(f, delimiter='\t')

for name in ['first-pass','comparison']:
    digest = hashlib.sha256((here / (name+'.md')).read_bytes()).hexdigest()
    assert digest == (here / (name+'.sha256')).read_text().split()[0], name

locations = [r for r in read(current / 'locations.tsv') if r['ink'] in wanted]
assert len(locations) == len(wanted)
assert {r['ink'] for r in locations} == wanted
assert not any(r['ink'] in wanted for r in read(current / 'held.tsv'))
codes = {r['code'] for r in read(current / 'key.tsv')}
runs = {r['word']:r for r in read(current / 'words.tsv') if wanted.intersection(r['ink'].split())}
for row in locations:
    assert row['code'] in codes
    run = runs[row['word']]
    assert row['ink'] in run['ink'].split()
    row.update(before=run['before'], after=run['after'])
snapshot = here / 'book.tsv'
if sys.argv[1:] == ['--snapshot']:
    with snapshot.open('w', encoding='utf-8', newline='') as f:
        w = DictWriter(f, fieldnames=locations[0].keys(), delimiter='\t', lineterminator='\n')
        w.writeheader()
        w.writerows(locations)
assert locations == list(read(snapshot)), 'Book has changed since comparison'
for md in here.glob('*.md'):
    for path in re.findall(r'\]\(([^)]+)\)', md.read_text()):
        if not path.startswith('https://'):
            assert (here / path.split('#')[0]).is_file(), (md,path)
print(f'{len(locations)} locations checked against the book, visual notes unchanged, local links resolve.')

"""Verify frozen notes and the seven current book locations relevant to the comparison."""
import csv
from pathlib import Path
import re
import subprocess
import sys
here = Path(__file__).resolve().parent
book = here.parent.parent / 'dictionary/10-review/visual/symbols/current'
subprocess.run(['sha256sum','--check','guides.sha256','first.sha256'], cwd=here, check=True)

def rows(path):
    with path.open(newline='') as f:
        yield from csv.DictReader(f, delimiter='\t')

ids = {str(n) for n in range(175132001,175132004)} | {str(n) for n in range(107006006,107006010)}
for name in ['raw.tsv','read.tsv']:
    assert [r['ink'] for r in rows(here/name)] == sorted(i for i in ids if i.startswith('175'))
locations = [r for r in rows(book/'locations.tsv') if r['ink'] in ids]
assert len(locations)==len(ids) and {r['ink'] for r in locations}==ids
held = {r['ink'] for r in rows(book/'held.tsv') if r['ink'] in ids}
assert held == {'175132003'}
keys = {r['code'] for r in rows(book/'key.tsv')}
runs = {r['word']:r for r in rows(book/'words.tsv') if r['word'] in ('17513201','10700602')}
for loc in locations:
    assert loc['code'] in keys or loc['ink'] in held
    run = runs[loc['word']]
    assert loc['ink'] in run['ink'].split()
    loc.update(before=run['before'], after=run['after'])
snapshot=here/'book.tsv'
if sys.argv[1:]==['--snapshot']:
    with snapshot.open('w',newline='') as f:
        w=csv.DictWriter(f, fieldnames=locations[0].keys(),delimiter='\t',lineterminator='\n')
        w.writeheader()
        w.writerows(locations)
assert locations == list(rows(snapshot))
for path in here.glob('*.md'):
    for ref in re.findall(r'\]\(([^)]+)\)', path.read_text()):
        if not ref.startswith('https://'):
            assert (here / ref.split('#')[0]).is_file(), ref
print('Seven locations verified. Local references resolve. 175132003 remains open.')

"""Verify the frozen observations and compare them with the current visual book."""
import csv
import hashlib
import io
import os
from pathlib import Path
import re
import sys
import subprocess

os.chdir(Path(__file__).parent)
root = Path('../../..')
current = root/'analysis/dictionary/10-review/visual/symbols/current'
for sums in ['first.sha256','guides.sha256']:
    subprocess.run(['sha256sum','-c',sums],check=True)
def read(path,delimiter='\t'):
    with open(path) as f:
        yield from csv.DictReader(f,delimiter=delimiter)
def rows(name):
    yield from read(current/(name+'.tsv'))

first = list(read('independent.tsv'))
ink = [str(n+i) for n,count in [(141034035,5),(148008001,4),(102005005,5),(105005016,5)] for i in range(count)]
assert len(first)==len(ink)==19
aux = ['141034033','141034034','102004007','102006007']
locs = [x for x in rows('locations') if x['ink'] in ink+aux]
loc = {x['ink']:x for x in locs}
assert len(loc)==len(locs)==len(ink+aux)
words = {x['word'] for x in locs}
runs = {x['word']:x for x in rows('words') if x['word'] in words}
held = {x['ink']:x for x in rows('held') if x['word'] in words}
assert set(held)=={'141034033'}
keys = {x['code'] for x in rows('key')}
out = io.StringIO()
fields = list(locs[0])+['initial','before_run','after_run','run_status','held_note']
writer = csv.DictWriter(out, fields, delimiter='\t',lineterminator='\n')
writer.writeheader()
for obs,i in zip(first+[{}]*len(aux),ink+aux):
    r = loc[i]
    run = runs[r['word']]
    assert i in run['ink'].split()
    if obs:
        assert r['scan']==obs['scan'] and r['folio']=='f'+obs['folio']
        assert r['code'] in keys and r['status']=='form'
        assert not r['aliases'] and not r['part'] and r['tentative']=='0'
    writer.writerow(dict(r,initial=obs.get('reading',''),before_run=run['before'],after_run=run['after'],
                         run_status=run['status'],held_note=held.get(i,{}).get('note','')))
def compare(path,expected):
    if sys.argv[1:]==['--save']:
        with open(path,'x') as f:
            f.write(expected)
    assert Path(path).read_text()==expected, f'Check changes in {path}'
compare('book.tsv',out.getvalue())
source = io.StringIO()
scans = {r['scan'] for r in locs}
for r in read(root/'index.csv',','):
    if r['order'] in scans:
        p = root/r['file']
        assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
        print(r['sha256'],'',p,file=source)
        if sys.argv[1:]!=['--save']:
            for ref in [r['yale_original_url'],str(p)]:
                assert ref in Path('README.md').read_text()
compare('originals.sha256',source.getvalue())
for doc in Path('.').glob('*.md'):
    for path in re.findall(r'\]\(([^)]+)\)',doc.read_text()):
        if not path.startswith('https://'):
            assert Path(path.split('#')[0]).is_file(),path
print('Verified four photographs, 19 assigned locations, four surrounding locations and local links.')

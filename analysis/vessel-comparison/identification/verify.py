"""Check the evidence links and main reported counts offline after running check.py."""
import csv, hashlib, re
from pathlib import Path
from urllib.parse import unquote
import os
os.chdir(Path(__file__).parent)
def read(file):
    with open(file) as h:return list(csv.DictReader(h,delimiter='\t'))
for f in Path('.').glob('*.md'):
    for path in re.findall(r'\]\(([^)]+)\)',f.read_text()):
        if not path.startswith('http'):
            assert Path(unquote(path.split('#')[0])).exists(), (f,path)
for name in ['inputs.tsv','sources.tsv']:
    for row in read(name):
        assert hashlib.sha256(Path(row['file']).read_bytes()).hexdigest()==row['sha256']
t=read('internal.tsv')
assert len(t)==19 and len({r['vessel'] for r in t})==16
assert [r['vessel'] for r in t if r['known']=='True']==['19','42','42','43']
t=read('exterior.tsv')
assert len({r['drawing'] for r in t})==78 and sum(bool(r['run']) for r in t)==74
assert len(read('repeated-captions.tsv'))==4
assert sum(int(r['inside_testable_4']) for r in read('row-comparison.tsv'))==14
assert [r['run'] for r in read('elsewhere.tsv')]==['18703109']
assert len(read('two-captions.tsv'))==92
assert all(r['comparison']=='different' for r in read('two-captions.tsv'))
assert not any(r['comparison']=='equal' for n in ('plant-pairs','prose-pairs','interior-pairs','alternate') for r in read(n+'.tsv'))
print('Checked links, hashes, counts and comparisons.')

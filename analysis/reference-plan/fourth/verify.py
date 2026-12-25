"""Check the evidence links, guide versions, recorded packets and reported totals."""
from pathlib import Path
import csv, hashlib, re
from urllib.parse import unquote
d=Path(__file__).resolve().parent
def read(name):
    with open(d/name) as f:return list(csv.DictReader(f,delimiter='\t'))
def digest(p):
    with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
count=0
for p in [*d.rglob('*.md'),d/'index.html']:
    for x in re.findall(r'\]\(([^)]+)\)' if p.suffix=='.md' else r'(?:src|href)="([^"]+)"',p.read_text()):
        u=x.split('#')[0].strip()
        if u and not u.startswith(('https://','http://')):
            assert (p.parent/unquote(u)).exists(),(p,u)
            count+=1
print(count,'local links')
for r in read('sources.tsv'):assert digest(d/r['local'])==r['sha256']
for r in read('gaps/guide.tsv'):assert digest(d.parents[2]/r['path'])==r['sha256']
for row in read('sites.tsv'):assert (d/'ink'/(row['detail']+'.png')).exists()
assert len(list((d/'readers').glob('*.md')))==34
ids=[r['ink'] for r in read('gaps/locations.tsv')]
assert len(ids)==len(set(ids))==5
for i in [1,2]:
    for k in ['raw','read']:
        assert [r['ink'] for r in read(f'gaps/{i}-{k}.tsv')]==ids
    rr=read(f'gaps/{i}-read.tsv')
    assert all(r['reading']==k['previous'] for r,k in zip(rr,read('gaps/private.tsv')) if k['role']=='control')
for suffix in 'abc':
    assert [r['item'] for r in read(f'tips/reader-{suffix}.tsv')]==list('ABCDEFGHIJ')
assert len(read('tips/reveal.tsv'))==10
rows=[r for r in read('context/index-strict.tsv') if r['independent']=='1']
def tally(rs):
    return len(rs),sum(x['truth']==x['left'] for x in rs),sum(x['truth']==x['common'] for x in rs)
known=[r for r in rows if r['kind']!='short']
assert tally(known)==(252,66,58)
assert tally([r for r in known if r['prefix']!='G1 G87'])==(166,49,49)
assert tally([r for r in known if r['kind']=='more'])==(114,5,10)
assert len(rows)-len(known)==36
assert len([r for r in read('substitute/extensions.tsv') if r['short'] not in r['long'].split()])==102
print('Verified',len(read('sources.tsv')),'Yale images,',len(read('sites.tsv')),'excerpts, visual reader packets and prediction totals')

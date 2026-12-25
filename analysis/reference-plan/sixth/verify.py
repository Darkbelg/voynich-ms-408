"""Check the evidence links, recorded readings and reported totals."""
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
        u=x.split('#')[0].split("?")[0].strip()
        if u and not u.startswith(('https://','http://')):
            assert (p.parent/unquote(u)).exists(),(p,u)
            count+=1
print(count,'local links')
from collections import Counter
sources=read('sources.tsv')
assert len(sources)==36
for r in sources:assert digest(d/r['local'])==r['sha256']
for r in read('../../germanic/ref/sources.tsv'):
    assert digest(d/'../../germanic/ref'/r['path'])==r['sha256']
with open(d/'../../bouchard-overlap/sources.csv') as f: r=next(csv.DictReader(f))
assert digest(d/'../../bouchard-overlap'/r['local_path'])==r['sha256']
assert len(read('sites.tsv'))==8
for z in ('alpha','beta'):
    assert len(read('sample/'+z+'.tsv'))==56
    assert (d/'readers'/(z+'.md')).exists()
pairs=read('sample/results.tsv')
assert Counter(r['comparison'] for r in pairs)=={'same tip':16,'loop before one':5,'loop before two':3,'check count':2,'open tip':2}
tr=read('triples.tsv')
assert len(tr)==110
assert sum(int(r['opposite']) for r in tr)==3
assert sum(int(r['same_row']) for r in tr)==4
assert [(r['start_a'],r['start_b']) for r in tr if r['opposite']==r['same_row']=='1']==[('193031028','194031028')]
def width(v):
    x,y,a,b=map(int,v.split())
    return a-x
assert sum(abs(width(r['box_a'])-width(r['box_b']))<=1 for r in tr)==2
for flag,key,via,n in [(False,'after',0,15),(False,'before',0,10),(True,'after',2,5),(True,'before',2,3)]:
    rows=[r['hit'] for r in read('restore.tsv') if r['task']==key and (r['scan'] in ('193','194'))==flag and r['hit']]
    assert (rows.count('1'),len(rows))==(via,n)
assert [(r['scan_s'],r['scan_l']) for r in read('parallels.tsv') if (r['mode'],r['method'],r['short_count'],r['long_count'],r['insertion'])==('index','neither','1','2','1')]==[('193','138'),('194','142')]
r=read('frequency.tsv')[7]
assert (r['one_hits'],r['one_total'],r['two_hits'],r['two_total'])==('2','146','2','130')
assert [(r['wins'],r['pairs']) for r in read('space/summary.tsv') if (r['fold'],r['feature'],r['sample'])==('test','room','all') and r['prefix'] in ('0','1')]==[('204.0','446'),('725.0','1534')]
s=read('context/summary.tsv')
assert [(s[i]['wins'],s[i]['pairs']) for i in [0,12,144]]==[('58','94'),('18','33'),('72','96')]
print('Verified original files, photographed pairs, repeat search, both continuation tests, insertion, spacing and context results.')

"""Verify offline references, source digests and the comparisons quoted in the report."""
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
    if set(p.relative_to(d).parts)&{'prior','originals'}: continue
    for x in re.findall(r'\]\(([^)]+)\)' if p.suffix=='.md' else r'(?:src|href)="([^"]+)"',p.read_text()):
        u=x.split('#')[0].split("?")[0].strip()
        if u and '+' not in u and not u.startswith(('https://','http://')):
            assert (p.parent/unquote(u)).exists(),(p,u)
            count+=1
print(count,'local links')
a=read('german/complete.tsv')
assert len(a)==190
assert [sum(int(r[k]) for r in a) for k in ('tokens','single','dan','gedan','getan')]==[3107196,2998574,2736,5,398]
assert [r['witness'] for r in a if all(int(r[k]) for k in ('dan','gedan','getan'))]==['F218']
assert all(not int(r[k]) for r in a for k in ('pre','post','reverse','repeat'))
b=[r for r in read('eligible.tsv') if r['mode']=='index' and int(r['scan'])!=3]
assert (len(b),sum(int(r['minimum'])>0 for r in b),sum(int(r['minimum'])>0 and int(r['total'])>=24 for r in b))==(2791,2112,1584)
assert [(r['correct'],r['at_peak']) for r in read('order.tsv') if r['n']=='4' and r['all']=='24']==[('4','1'),('3','1'),('4','1'),('4','1'),('4','2')]
assert [(r['get3'],r['get4']) for r in read('sensitivity.tsv')][::4]==[('8','0'),('80','3')]
c=[r for r in read('frames.tsv') if r['mode']=='index' and r['left']!=r['right']]
assert [sum(r['howmany']==k for r in c) for k in ('1','2')]==[24,14]
assert [(r['first'],r['left']) for r in c if r['kind']=='curl']==[('195006007','marked')]
assert sum(r['kind']=='long pair' for r in c)==2
assert sum(r['outside']=='1' for r in c)==15
assert [tuple(r[k] for k in ('lobes','shafts','lobes_seen','shafts_seen','shared')) for r in read('grammar.tsv') if r['subset']=='other' and r['mode']=='index' and r['side']=='next' and r['prefix']=='1' and r['slants']=='1']==[('4','20','3','17','1'),('4','1','3','1','0')]
print('Comparison totals passed')
files={}
for ledger in ('degree/sources.tsv','german/external.tsv','../../germanic/ref/sources.tsv'):
    for r in read(ledger):files[(d/ledger).parent/r['path']]=r['sha256']
assert len(read('german/external.tsv'))==685
for r in a:
    if r['witness'] in ('F164','F218','F309'):files[d/'german/originals'/(r['witness']+'.xml')]=r['sha256']
# The rubric and variant source lists also include index-only controls.
for ledger in ('photos.tsv',):
    for r in read(ledger):files[d.parents[2]/r['file']]=r['sha256']
for p,h in files.items():assert digest(p)==h,p
print(len(files),'source digests passed')

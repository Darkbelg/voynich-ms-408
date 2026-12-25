"""Offline references, source checksums and principal results. Use Python 3.11+."""
from pathlib import Path
import csv,hashlib,re
from urllib.parse import unquote
from collections import Counter
d=Path(__file__).resolve().parent
repo=d.parents[2]
def data(s):
 with (d/s).open() as f:return list(csv.DictReader(f,delimiter='\t'))
def digest(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
bad=[];n=0
for p in [*d.rglob('*.md'),d/'index.html']:
 if p.parent.name=='prior' or p.name=='Bouchard.md':continue
 for m in re.findall(r'\]\(([^)]+)\)' if p.suffix=='.md' else r'(?:src|href)="([^"]+)"',p.read_text()):
    v=unquote(m.split('#')[0].strip())
    if not v or v.startswith(('http:','https:')) or '+' in v:continue
    dest=p.parent/v
    if not dest.exists():bad.append([str(p.relative_to(d)),v])
    n+=1
assert not bad,bad
print(n,'local references',flush=True)
files={}
for ledger in ('photos.tsv','fullwords/photos.tsv','fullwords/inputs.tsv','qualities/inputs.tsv','interruption/photos.tsv','interruption/late-photos.tsv','qualities/faces.tsv'):
 for r in data(ledger):
    p=repo/(r.get('file') or r['path'])
    if 'overview' in r:files[repo/r['overview']]=r['overview_sha256']
    if 'overview' not in r or p.is_file():files[p]=r['sha256']
for r in data('external.tsv'):files[d/r['path']]=r['sha256']
for f in ['interruption/frozen.sha256','qualities/plan.sha256','qualities/reproducibility.sha256']:
 p=d/f
 for ln in p.read_text().splitlines():
    sha,name=ln.split(maxsplit=1);files[p.parent/name]=sha
for p,h in files.items():assert digest(p)==h,p
for r in data('regions.tsv'):assert (d/r['output']).is_file()
print(len(files),'hashes passed',flush=True)
for k in ('index','trial'):
 z=[r for r in data('tests.tsv') if r['mode']==k and r['strict']=='0' and r['n']=='3']
 assert [r['source'] for r in z if int(r['prefix'])]==['136033001 136034001 136035001']
 if k=='index':assert len(z)==21
q=[r for r in data('allbook.tsv') if r['n']=='3' and r['rule']=='prefix']
assert len(q)==1 and q[0]['ink']=='136005013 136005018 136005023' and q[0]['windows']=='23203'
assert [r['other'] for r in data('allbook.tsv') if r['rule']=='insert']==['136','137','195']
assert [r['ink'] for r in data('uncut.tsv') if r['full']=='1']==[q[0]['ink']] and len(data('uncut.tsv'))==14
assert (len(data('loose.tsv')),len(data('two.tsv')))==(7,34)
assert [(r['total'],r['local']) for r in data('broadcount.tsv')[:3]]==[('21','1'),('97','1'),('97','11')]
r=data('orders.tsv')[6]
assert (r['tested'],r['home_orders'])==('990','1')
assert [(r['width'],r['positions'],r['box_width']) for r in data('room.tsv')[10:12]]==[('110','3','85'),('114','3','104')]
assert len([r for r in data('tip.tsv') if r['other'] in ['135','136']])==14
for f in ['desk-a','desk-b']:
 s=(d/f/'fifth.md').read_text()
 assert all(i in s for i in ['135085025','135085028','136016016','135085015','135084009'])
assert list(data('qualities/outcomes.tsv')[0].values())[1:4]==['9','7','13']
r=data('interruption/held-scores.tsv')[3]
assert (r['rows'],r['drawing'],r['sites'],r['ordinary'])==('136','25','630','13')
q=Counter((r['role'],r['opening']) for r in data('interruption/late-shafts.tsv') if int(r['scan']) not in (165,171))
assert [q[k,x] for k in ['plant','ordinary'] for x in ('G75+G3','G3')]==[7,0,5,5],q
assert list(data('fullwords/summary.tsv')[2].values())[4:8]==['34','20','6','2']
s=[data(c+'/sources.tsv')[3] for c in ('early','pools','late')]
assert [sum(int(r[k]) for r in s) for k in ('n','matched','none','one','both','two')]==[106,11,5,4,2,0]
print('Counts, widths and held comparisons passed.')

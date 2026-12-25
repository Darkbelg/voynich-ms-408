"""Verify the offline comparison and cited counts. No web access."""
import csv,hashlib,re,json
from pathlib import Path
from urllib.parse import unquote
d=Path(__file__).resolve().parent
repo=d.parents[2]
def data(s):
 with (d/s).open() as f:return list(csv.DictReader(f,delimiter='\t'))
def digest(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
bad=[];n=0
for p in [*d.rglob('*.md'),d/'index.html']:
 if 'previous' in p.parts:continue
 for m in re.findall(r'\]\(([^)]+)\)' if p.suffix=='.md' else r'(?:src|href)="([^"]+)"',p.read_text()):
    v=unquote(m.split('#')[0].strip())
    if not v or v.startswith(('http:','https:')) or '+' in v:continue
    dest=p.parent/v
    if not dest.exists():bad.append([str(p.relative_to(d)),v])
    n+=1
assert not bad,bad
print(n,'local references',flush=True)
files={}
for ledger in ('photos.tsv','ninecontrol/photo.tsv','newdomain/inputs.tsv','ninecontrol/inputs.tsv'):
 for r in data(ledger):
    p=repo/(r.get('file') or r['path'])
    files[p]=r['sha256']
# The block search consumes the local inventory, not all 130 underlying photographs.
with (repo/'index.csv').open() as f: yale={r['file']:r for r in csv.DictReader(f)}
for r in data('newdomain/photos.tsv'):
    assert yale[r['file']]['sha256']==r['sha256']
    if (repo/r['file']).exists():files[repo/r['file']]=r['sha256']
for r in data('external.tsv'):files[d/r['path']]=r['sha256']
for line in (d/'monthword/validation.sha256').read_text().splitlines():
 h,name=line.split();files[d/'monthword'/name]=h
for r in data('monthword/sources.tsv'):files[d/'monthword'/r['local']]=r['sha256']
for p,h in files.items():assert p.is_file() and digest(p)==h,p
print(len(files),'hashes passed',flush=True)
doc=(d/'index.html').read_text()
regs=json.loads(re.search('const regions=(.+)',doc)[1])
for r in data('regions.tsv'):
 assert (d/r['output']).is_file()
 assert regs[r['name']]==[*[int(r[k]) for k in ('scan','x','y','width','height')],r['output']]
for name in ['reader-a','reader-b']:
 s=(d/name/'prose.md').read_text()
 for ink in (95008009,95008013,95008019,95008020,95008024,95007007,95007015,119031008,154030025,178005040,132061005):
    assert str(ink) in s
assert [(r['occurrences'],r['with_next'],r['trio']) for r in data('target-summary.tsv')[:4]]==[('83','75','0'),('3','3','0'),('55','53','1'),('2','1','0')]
assert [r['first'] for r in data('target.tsv') if r['mode']=='index' and r['after']=='G63 G57 G54']==['178005032']
assert [r['first'] for r in data('two-lines.tsv') if r['mode']=='index' and r['scope']=='fixed' and r['pool']=='1' and r['tagged']=='0']==['95007005','95008014']
assert [list(r.values())[6:] for r in data('opportunities.tsv')[:4]]==[['0','0','0','0','0'],['2','0','0','2','0'],['2','0','0','2','0'],['53','18','12','21','2']]
a=data('all-errors.tsv')[0];assert (a['runs'],a['own'],a['two'])==('1305','0.052088','0.051807')
assert [(r['segment'],r['wheel']) for r in data('alternative.tsv') if r['reading']=='both']==[('56','73r'),('59','73r'),('61','72v2')]
assert [(r['captions'],r['matched_captions'],r['aligned']) for r in data('turns.tsv') if r['group']=='others' and r['complete_required']=='1' and r['minimum']=='1' and r['tolerance']=='10']==[('208','17','0')]
assert [(r['count'],r['assigned'],r['forms_anywhere']) for r in data('newdomain/summary.tsv')[8:9]]==[('37','0','0')]
assert [(r['sources'],r['matched'],r['main'],r['always63']) for r in data('scores.tsv') if r['mode']=='index' and r['form']=='whole' and r['near']=='*' and r['end']=='G799' and r['zone'] in ('pools','late')]==[('46','11','6','5'),('179','31','11','11')]
print('Readings, caption and wheel tests, edge forecast, four-way and adjacent comparisons passed.')

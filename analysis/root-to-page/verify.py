from pathlib import Path
import csv,hashlib,re,json,collections
from urllib.parse import unquote
from PIL import Image
def read(n):return list(csv.DictReader(open(n)))
for line in Path('pictures.sha256').read_text().splitlines():
 h,p=line.split('  ');assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h,p
for p in Path('.').rglob('*.md'):
 for rel in re.findall(r'\]\(([^)]+)\)',p.read_text()):
  if rel.startswith(('http','#')):continue
  assert (p.parent/unquote(rel.split('#')[0])).exists(),(p,rel)
for r in read('sources.csv'):
 p=Path(r['file']);assert p.exists(),p
 assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256'],p
print('Provenance and local citations passed')
nodes=read('inventory.csv')
assert collections.Counter(r['code'][0] for r in nodes)==dict(X=238,Y=134,Z=4)
assert {int(r['id']) for r in nodes if r['code'][0]=='X'}==set(range(1,242))-{39,217,228}
for r in nodes:
 for l,h,w in [('left','right','width'),('top','bottom','height')]:assert 0<=int(r[l])<int(r[h])<=int(r[w]),r
 for p in ['crops/'+r['code']+'.jpg','context/'+r['scan']+'.jpg']:
  with Image.open(p) as im:im.verify()
pairs=read('comparisons.csv')
assert len({(r['x'],r['y']) for r in pairs if r['level']=='short'})==18
assert len({(r['x'],r['herbal']) for r in pairs if r['source']})==35
assert len({r['x'] for r in pairs if r['reader']=='earlier'})==238
assert all(r['support'] and r['objection'] for r in pairs)
pred=read('predictions.csv');assert len(pred)==22 and sum(r['eligible']=='True' for r in pred)==9
assert not any(r['all'] or r['opening'] for r in pred if r['eligible']=='True')
print('Inventory, images, pairings and prediction coverage passed')

"""Offline checks for the study's own records and local citations. No HTTP requests."""
from pathlib import Path
import hashlib,csv,json,re
from PIL import Image
def sha(p):
 return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def rows(p):
 return list(csv.DictReader(open(p)))
refs=[]
for p in Path('.').glob('*.md'):
 for loc in re.findall(r'\]\(([^)]+)\)',p.read_text()):
  if loc.startswith(('http://','https://')):continue
  name=loc.split('#')[0]
  assert Path(name).is_file(),(p,name)
  refs.append(name)
print(len(refs),'local Markdown references resolve across the study documents,',len(set(refs)),'distinct files.')
originals=set()
for ledger in ('sources.csv','vatican.csv','figures.csv'):
 records=rows(ledger)
 for r in records:
  assert r['sha256']==sha(r['local']),r['local']
  originals.add(Path(r['local']))
  if ledger=='vatican.csv':
   assert not r['error']
   with Image.open(r['local']) as a:
    assert a.size==(int(r['width']),int(r['height']))
    a.verify()
 print(ledger,len(records),'file digests match.')
missing=[str(p) for p in Path('originals').rglob('*') if p.is_file() and p not in originals and p.name!='.DS_Store']
assert not missing,missing
manifest=json.load(open('originals/urb.json'))['sequences'][0]['canvases']
pages=rows('vatican.csv')
assert len(manifest)==len(pages)==234
for i,(c,r) in enumerate(zip(manifest,pages),1):
 assert c['label']==r['folio'] and int(r['canvas'])==i
 assert r['url']==c['images'][0]['resource']['service']['@id']+'/full/full/0/default.jpg'
print('Every Vatican canvas maps in order to its local full delivery. Every original file is inventoried.')
for file in ('key.csv','extra.csv'):
 for r in rows(file):
  assert sha(r['file'])==r['source_sha256']
  with Image.open(r['file']) as a,Image.open('derived/'+r['code']+'.png') as b:
   x,y,z,t=[int(r[k]) for k in ('left','top','right','bottom')]
   assert 0<=x<z<=a.width and 0<=y<t<=a.height
   assert a.crop((x,y,z,t)).tobytes()==b.tobytes(),r['code']
 print(file,len(rows(file)),'source rectangles in bounds, native crop pixels identical.')
for p in ('before.sha256','readers.sha256','selection.sha256','greek.sha256','followup-rule.sha256'):
 for line in Path(p).read_text().splitlines():
  digest,name=line.split('  ',1)
  assert sha(name)==digest,name
 print(p,'matches.')
print('Local link, file and crop checks only. Interpretation, original retrieval dates and live URLs are outside this check.')

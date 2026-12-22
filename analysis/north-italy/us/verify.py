"""Audit preserved files, gallery references and every Yale PDF page offline."""
import re, csv, hashlib, subprocess, json, os
from pathlib import Path
from PIL import Image

os.chdir(Path(__file__).resolve().parent)
source=list(csv.DictReader(open('sources.tsv'),delimiter='\t'))
files={p for p in Path('originals').rglob('*') if p.is_file()}
assert files==set(Path(r['path']) for r in source) and len(source)==len(files)
for row in source:
 f=Path(row['path'])
 with f.open('rb') as h:
  assert hashlib.file_digest(h,'sha256').hexdigest()==row['sha256'] and f.stat().st_size==int(row['bytes']), f
 if f.suffix=='.jpg':
  with Image.open(f) as im: im.load()
print(len(files),'checked sources')
manifest=json.loads(Path('originals/paneth/manifest.json').read_text())
s=subprocess.check_output(['pdftotext','-layout','originals/paneth/volume.pdf','-']).decode()
pdf_ids=re.findall(r'Image ID:\s*([0-9]+)',s)
assert pdf_ids==[item['id'].split('/')[-1] for item in manifest['items']]
print(len(pdf_ids),'Yale canvases in order')
index=Path('index.html').read_text()
for d,n,extras in [('m873',187,47),('m355',15,15)]:
 folder=Path('originals',d)
 records=sorted(folder.glob('[0-9][0-9][0-9].html'))
 pictures=set(p.name for p in folder.glob('*.jpg'))
 expected=set(re.findall(r"icaimages/\d+/([^']+\.jpg)",(folder/'index.html').read_text()))
 published={re.search(r'ZOOMIMAGE.*?/([^/]+\.jpg)"',p.read_text())[1] for p in records}
 assert expected==published and len(expected)==len(records)==n and expected<=pictures
 assert len(pictures)-len(expected)==extras and all(f'originals/{d}/{x}' in index for x in pictures)
 print(d,n,'folios and',extras,'details')
ids=re.findall(r'\bid="([^"]+)"',index)
assert len(ids)==len(set(ids))
links=re.findall(r'(?:href|src)="([^"]+)"',index)+re.findall(r'\]\(([^)]+)\)',Path('findings.md').read_text())
for url in links:
 if url.startswith('http'):continue
 path,sep,frag=url.partition('#')
 if path:assert Path(path).exists(),url
 if sep and path in ['','index.html']:assert frag in ids,url
print('All local references resolve')

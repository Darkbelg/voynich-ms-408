"""One-time supplement integrity gate. Run in supplement-01 once the reader files are final."""
import hashlib,csv,re
from pathlib import Path
def digest(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for block in iter(lambda:f.read(1048576),b''):h.update(block)
 return h.hexdigest()
def table(p):return list(csv.DictReader(open(p),delimiter='\t' if p.endswith('tsv') else ','))
assert digest('../frozen.sha256')=='d6a6301778631ad2a078c776df7156abe6ffde57cac3470249b9fca4e40c0f22'
for line in Path('../frozen.sha256').read_text().splitlines():
 sha,path=line.split('  ',1);assert digest(Path('..')/path)==sha,path
print('Version 1 intact')
eligible={r['scan'] for r in table('../../10-checks/split.csv') if 135<=int(r['scan'])<=158 and r['split']=='development'}
assert eligible=={r['order'] for r in table('sources/index.csv')}
for r in table('sources/index.csv'):
 assert digest(Path('../../../..')/r['file'])==r['sha256']
print('Eligible TIFFs verified',len(eligible))
raw={r['raw']:table(r['raw']) for r in table('ledger.csv')}
spans=table('spans.tsv');origins=table('origins.csv')
assert len(spans)==len(origins)==8501 and len(raw)==50
assert sum(map(len,raw.values()))==len(spans)+len(table('interruptions.tsv'))
for i,(r,o) in enumerate(zip(spans,origins),2):
 assert i==int(o['row']) and r==raw[o['source']][int(o['raw_row'])-2] and r['scan'] in eligible
assert len({(r['scan'],r['panel'],r['reader'],r['batch']) for r in table('runs.csv')})==280
assert {r['panel'] for r in table('frontier.csv')}=={r['panel'] for r in table('sources/panels.csv')}
for r in table('seams.csv'):assert Path(r['context']).is_file()
paths=sorted(p for p in Path('.').rglob('*') if p.is_file() and p.name not in ('frozen.sha256','.DS_Store'))
links=0
for p in paths:
 if p.suffix=='.md':
  for url in re.findall(r'\]\(([^)]*)\)',p.read_text()):
   if not url.startswith(('https://','http://')) and url!='frozen.sha256':
    assert (p.parent/url).is_file(),(p,url)
    links+=1
print('Verified origins',len(spans),'and offline links',links)
with open('frozen.sha256','x') as f:
 for p in paths:f.write(digest(p)+'  '+str(p)+'\n')
print('Manifest',len(paths),digest('frozen.sha256'))

from local import *
from collections import Counter
import re
def digest(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
original=Path('../frozen.sha256')
errors=[]
for line in original.read_text().splitlines():
 expected,rel=line.split('  ',1)
 if digest(original.parent/rel)!=expected:errors.append(rel)
assert not errors,errors
print(len(original.read_text().splitlines()),'unchanged v1 files')
paths=['../frozen.sha256','../coverage.csv','../remaining.tsv','../bands.csv','../navigation.csv','../sources.csv','../spans.tsv','../../10-checks/split.csv','../../10-checks/READY.md','../../10-checks/protocol.md','../../../../index.csv']
with open('inputs.sha256','w') as f:
 for name in paths:f.write(digest(name)+'  '+name+'\n')
 for s in sorted(dev):f.write(sources[s]['sha256']+'  '+str(source(s))+'\n')
for f in Path('.').rglob('*.md'):
 for link in re.findall(r'\]\(([^)]+)\)',f.read_text()):
  if not link.startswith('http') and link!='frozen.sha256':assert (f.parent/link).is_file(),(f,link)
for f in ['lead/edge.tsv','continuation.tsv','windows.tsv','spans.tsv']:
 for r in read(f):
  assert int(r['scan']) in dev and panels[r['panel']]['scan']==r['scan'] and intersect(box(r),safe(r['panel']))==box(r),(f,r)
for k,n in [('windows.tsv','crop'),('locator.tsv','native_crop'),('sources.csv','local_source')]:
 assert all(Path(r[n]).is_file() for r in read(k))
assert all(len(row)==13 for row in csv.reader(open('spans.tsv'),delimiter='\t'))
assert len(read('assignment.csv'))==len(read('windows.tsv'))*2
assert all(Counter(r['window'] for r in read('assignment.csv'))[w['id']]==2 for w in read('windows.tsv'))
assert len(read('locator.tsv'))==len(read('spans.tsv'))
print('offline links, scan bounds, map and table dimensions checked')
files=sorted(p for p in Path('.').rglob('*') if p.is_file() and p.name not in ['frozen.sha256','.DS_Store'] and '__pycache__' not in p.parts)
with open('frozen.sha256','w') as f:
 for p in files:f.write(digest(p)+'  '+str(p)+'\n')
print(len(files),'frozen')

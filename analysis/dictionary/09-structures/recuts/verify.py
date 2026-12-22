"""Check the frozen inputs, current joins and original paths without network access."""
from panels import *
import re,hashlib
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for base,f in [(D,'recuts/selection'),(D,'recuts/match/plan'),(T,'key'),(T,'match/continuation'),(T,'same/lock'),(T,'same/output-fix'),(T/'angle','plan'),(T/'angle','selection')]:
 for line in (base/(f+'.sha256')).read_text().splitlines():
  value,path=line.split('  ',1)
  if path=='context.py':path='match/context-at-selection.txt'
  if path=='same.py' and f=='same/lock':path='same/original.py.txt'
  assert digest(base/path)==value,(base,f,path)
maps=json.load(open(D/'maps.json'))
scan=read(T/'scans.csv',',')
status={addr(r):int(r['exposure_warning'])for r in read(T/'start.csv',',')}
for j,(p,c,l)in enumerate(zip(pages,scan,read(D/'coverage.csv',',')),1):
 assert j==int(c['scan'])==p['n']==int(l['scan'])
 assert int(c['all_boxes'])==len(maps[str(j)])==int(l['after'])
 assert (D/p['file']).is_file()and (A/p['frame']).is_file()and (D/l['local_tiff']).is_file()
assert len(scan)==j==213
assert sum(int(c['no_selection'])for c in scan)==29019
assert sum(int(c['all_boxes'])for c in scan)==36493
assert sum(int(c['recut'])for c in scan)==4320
for f in [T/'context.csv',*T.glob('*/context.csv')]:
 for r in read(f,','):
  assert (f.parent/r['source']).resolve()==(D/pages[int(r['scan'])-1]['file']).resolve()
for f in (T/'report.md',D/'report.md',D/'method.md',*T.glob('*/chain-*.md'),*T.glob('rows-*.md'),*T.glob('side-*.md'),*T.glob('match/extended-*.md')):
 for link in re.findall(r'\]\(([^)#]+)',f.read_text()):
  if not link.startswith('http'):assert (f.parent/link).exists(),(f,link)
for f,cols in [('observations',['scan box']),('angle/scores',['scan first second']),('match/ranking',['scan box','whole left right','parts first last'])]:
 for r in read(T/(f+'.csv'),','):
  for group in cols:
   p,*ks=group.split();n=int(r[p])
   assert n not in (2,207,208) and not any(g<=n<=g+5 for g in (37,83,127,145,178,195))
   assert all(status[n,r[k]]==0 for k in ks)
  if f=='match/ranking':assert min(abs(int(r[v])-int(r['scan']))for v in ('whole','parts'))>=5
print('New inputs, all 213 map and source addresses, coverage totals, report links and exclusions passed.')

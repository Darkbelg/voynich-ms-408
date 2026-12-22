from assemble import *
import hashlib
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
for lock in ('plan','context','selection','scoring','named/plan','named/presentation','named/selection','unassigned/plan','unassigned/print-fix','unassigned/selection','outer/plan','outer/selection'):
 for line in (M/(lock+'.sha256')).read_text().splitlines():
  value,path=line.split('  ',1)
  if path=='publish.py':path='outer/initial/publish.py'
  if path=='unassigned.py'and lock=='unassigned/plan':path='unassigned/initial.txt'
  assert digest(M/path)==value,(lock,path)
raw=table(M/'observations.csv')
added=table(M/'outer/observations.csv')
assert {addr(r)for r in raw if not r['profile']}=={addr(r)for r in added}
assert len(added)==6454 and sum(bool(r['second'])for r in added)==648
a={r['id']:r for r in added}
for f in ('predictions.csv','unassigned/scores.csv','named/scores.csv'):
 for r in table(M/f):
  if 'id'in r:assert r['id']not in a
  if 'reader1'in r:
   for k in ('reader1','reader2'):
    f0,line=r[k].split('#L')
    assert (D/f0).read_text().splitlines()[int(line)-1].startswith(r['trial']+'\t'+r.get('side',r.get('choice'))+'\t')
for r in table(M/'scans.csv'):
 n=int(r['scan'])
 assert int(r['all_boxes'])==sum(int(r[k])for k in 'reserved control exposure outside single linked'.split())==len([k for k in boxes if k[0]==n])
for f in (M/'report.md',D/'method.md',D/'report.md',*(M/'passages').glob('*.md')):
 for x in re.findall(r'\]\(([^)#]+)',f.read_text()):
  if '://'not in x:assert (f.parent/x).exists(),(f,x)
for r in table(M/'passages/extended.csv'):
 j=int(r['panel'])-8
 assert rect(r)==rect(read(M/'sites.tsv')[6+j])
print('All new study digests, reader files, exclusions, positions and local report paths verified.')


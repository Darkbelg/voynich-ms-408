from prepare import *
from collections import Counter
import re
def tab(p):
 with open(p) as f:return list(csv.DictReader(f,delimiter='\t'))
a=rows('assignment.csv')
assert len(a)==104 and Counter(int(r['scan']) for r in a)==Counter({s:2 for s in dev})
for i in range(1,11,2):
 def seq(n):return [int(r['scan']) for r in a if int(r['reader'])==n]
 assert seq(i)==seq(i+1)[::-1]
assert len(rows('coverage.csv'))==60 and len(rows('readings.csv'))==314
assert len(rows('ledger.csv'))==10
for f in Path('.').rglob('*.csv'):
 for r in rows(f):assert None not in r and None not in r.values(),(f,r)
for f in Path('.').rglob('*.md'):
 for t in re.findall(r'\]\(([^)]+)\)',f.read_text()):
  if f==Path('report.md') and t=='frozen.sha256':continue
  if not t.startswith('https://'):assert (f.parent/t).is_file(),(f,t)
for r in rows('readings.csv'):
 for k in ['notes','spans','coverage']:assert Path(r[k]).is_file()
for r in rows('details.csv'):assert Path(r['file']).is_file()
rr=tab('spans.tsv')
assert len(rr)==sum(int(r['spans']) for r in rows('coverage.csv') if r['spans'])
assert {(r['reader'],int(r['scan'])) for r in rr}=={('r'+r['reader'],int(r['scan'])) for r in a}
assert all(int(r['scan']) in dev for r in rows('sources.csv')+rows('intervals.csv')+rows('outside.csv')+rows('lines.csv'))
assert len(rows('sources.csv'))==52 and len(rows('intervals.csv'))==50
files=sorted(p for p in Path('.').rglob('*') if p.is_file() and p.name!='frozen.sha256' and '__pycache__' not in p.parts and not p.name.startswith('.'))
files += [Path('../10-checks')/name for name in ['split.csv','protocol.md','READY.md']]+[root/'index.csv',root/'inventory/panels.csv']
with open('frozen.sha256','w') as f:
 for p in files:print(hashlib.sha256(p.read_bytes()).hexdigest(),p,sep='  ',file=f)
print(f'Validated local links, {len(a)} assignments, {len(rr)} spans. Sealed {len(files)} files and controls.')

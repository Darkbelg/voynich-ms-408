from inputs import *
import re
from collections import Counter
out=Path('frozen.sha256')
assert not out.exists()
def tsv(p):return read(p,'\t')
def key(r):return r['reader'],r['line'],r['order']
rows=tsv('spans.tsv');ledger=read('ledger.csv')
assert {r['reader'] for r in ledger}=={'r'+p['reader'] for p in pairs}
assert len(read('coverage.csv'))==8 and {int(r['scan']) for r in read('coverage.csv')}==S
assert len(read('assignment.csv'))==160
assert len(read('tracks.csv'))==268
assert len(read('registration.csv'))==sum(r['status'] not in ['blank','drawing'] for r in rows)
assert len(read('unresolved.csv'))==sum(r['status'] in ['unfinished','unreadable'] for r in rows)
assert len(rows)==len(set(map(key,rows)))
assert {int(r['scan']) for r in rows}==S
raw=[]
for r in ledger:
 assert Path(r['notes']).is_file() and Path(r['assignment']).is_file()
 rr=tsv(r['raw']);assert len(rr)==int(r['records'])
 raw.extend(rr)
assert sorted(raw,key=key)==sorted(rows,key=key)
for r in rows+tsv('lead-marks.tsv')+tsv('lead-bands.tsv'):
 s=int(r['scan']);assert s in S and idx[s]['yale_label']==r['panel'] and len(r)==13 and None not in r and None not in r.values()
 x,y,t,v=[int(r[k]) for k in ('x0','y0','x1','y1')]
 assert 0<=x<t<=int(idx[s]['width']) and 0<=y<v<=int(idx[s]['height']),(r,x,y,t,v)
assert len(tsv('lead-bands.tsv'))==687 and len(tsv('lead-marks.tsv'))==29
assert len(read('measurements.csv'))==29
links=0
for f in Path('.').rglob('*.md'):
 for loc in re.findall(r'\]\(([^)\n]+)\)',f.read_text()):
  if loc.startswith('https://'):continue
  assert (f.parent/loc.split('#')[0]).is_file(),(f,loc)
  links+=1
paths=[p for p in Path('.').rglob('*') if p.is_file() and p.name!='.DS_Store' and '__pycache__' not in p.parts]
entries=[f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p}\n" for p in sorted(paths)]
entries.extend(f"{r['sha256']}  {r['local']}\n" for r in read('sources.csv'))
with out.open('x') as f:f.writelines(entries)
print('checked',links,'local links,',len(rows),'unmodified records,',len(entries),'hashes')

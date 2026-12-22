"""One-way supplement snapshot. Run from the supplement root after collection."""
from register import *
from urllib.parse import unquote
manifest=Path('manifest.sha256')
assert not manifest.exists(),'Do not replace a sealed supplement'
groups,targets,raw,files,tasks=collect()
assert len(files)==70 and len(tasks)==586 and len(targets)==293
assert set(int(w['scan']) for w in targets.values())==dev
assert set(Path('views').glob('*.png'))=={Path(w['view']) for w in targets.values()}
for k,w in targets.items():
 s=int(w['scan']);i=((s-1)//12)*2+1
 assert set(groups[k])=={f'r{i:02}',f'r{i+1:02}'}
 assert f']({w["view"]})' in Path('sources.md').read_text()
assert len(read('ledger.csv'))==len(files)
assert len(read('assignment.csv'))==len(tasks)
cov=read('coverage.csv')
assert len(cov)==60 and {int(r['scan']) for r in cov if r['status']=='partial'}==dev
assert {int(r['scan']) for r in cov if r['status']=='excluded test'}==set(range(1,61))-dev
def key(r):return r['reader'],r['line'],r['order']
rows=table('new-spans.tsv')
assert len(rows)==len(raw)==len(set(map(key,raw)))
orig={key(r):r for r in raw}
corrections={(key(r),r['field']):(r['reported'],r['shared']) for r in read('bounds.csv')}
changed={}
for r in rows:
 w=targets[r['line'][:3]];s=int(r['scan']);x,y,t,v=rect(r)
 assert s in dev and s==int(w['scan']) and r['panel']==panel[s]
 assert int(w['crop_x0'])<=x<t<=int(w['crop_x1']) and int(w['crop_y0'])<=y<v<=int(w['crop_y1'])
 o=orig[key(r)]
 for k in r:
  if r[k]!=o[k]:
   assert k in {'x0','y0','x1','y1'}
   changed[key(r),k]=(o[k],r[k])
assert changed==corrections
assert len(read('registration.csv'))==sum(r['status'] not in ['blank','drawing'] for r in rows)
assert len(read('exceptions.csv'))==sum(r['status'] in ['unreadable','unfinished'] for r in rows)
assert len(read('anchors.csv'))==25
for r in read('anchors.csv'):
 for side in 'ab':
  assert r['spans_'+side]
  for n in r['spans_'+side].split():
   a=orig[r['reader_'+side],r['line_'+side],n]
   x,y,t,v=rect(a)
   assert x<=int(r['x'])<t and y<=int(r['y'])<v and a['scan']==r['scan']
for f in Path('.').rglob('*.csv'):
 for r in read(f):
  if 'scan' in r and f.name!='coverage.csv':assert int(r['scan']) in dev,f
assert len(read('provenance.csv'))==len(dev)
for r in read('provenance.csv'):
 p=Path(r['local']);assert p.exists() and r['sha256']==index[int(r['scan'])]['sha256']
links=0
for f in Path('.').rglob('*.md'):
 for loc in re.findall(r'\]\(([^)\n]+)\)',f.read_text()):
  if loc.startswith('https://'):continue
  assert (f.parent/unquote(loc.split('#')[0])).is_file(),(f,loc)
  links+=1
paths=[p for p in Path('.').rglob('*') if p.is_file() and p.name!='.DS_Store' and '__pycache__' not in p.parts]
paths.extend([root/'index.csv',root/'inventory/panels.csv']+[Path('../../10-checks')/name for name in ['split.csv','protocol.md','READY.md']])
lines=[f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p}\n" for p in sorted(paths)]
with manifest.open('x') as out:out.writelines(lines)
print('inspected',len(rows),'records,',links,'offline links,',len(lines),'manifest entries')

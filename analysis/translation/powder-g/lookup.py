"""Reproduce the location check and same-scale comparison after the first observations."""
import subprocess,json,re
from crops import *
T=R/'analysis/dictionary/10-review/visual/symbols/current'
def load(path):
 with path.open() as f: yield from csv.DictReader(f,delimiter='\t')
def save(path,data):
 with (D/path).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=data[0].keys(),delimiter='\t',lineterminator='\n')
  w.writeheader()
  w.writerows(data)
def overlap(j):
 x,y,X,Y=map(int,j['box'].split())
 a,b,c,d=areas[int(j['scan'])]
 return X>a and x<c and Y>b and y<d
def book(mode,runs):
 raw=subprocess.check_output(['node',str(R/'analysis/parallel/inventory.cjs'),'--mode',mode,*map(str,areas)],cwd=R,text=True)
 return [j for j in map(json.loads,raw.splitlines()) if str(j['word']) in runs]
assert hashlib.sha256((D/'first.md').read_bytes()).hexdigest()==(D/'first.sha256').read_text().split()[0]
src=[j for j in load(R/'analysis/grounding/sources.tsv') if int(j['order']) in areas]
for j in src:
 j['file']='../'+j['file']
 meta=S[int(j['order'])]
 assert hashlib.sha256((D/j['file']).read_bytes()).hexdigest()==j['sha256']==meta['sha256']
 assert j['yale_original_url']==meta['yale_original_url']
save('sources.tsv',src)
loc=[j for j in load(T/'locations.tsv') if int(j['scan']) in areas]
runs={j['word'] for j in loc if overlap(j)}
rows=[j for j in loc if j['word'] in runs]
words={j['word']:j for j in load(T/'words.tsv') if j['word'] in runs}
forms=book('forms',runs)
parts=book('parts',runs)
marks={str(m['id']):m for m in forms}
keys={j['code'] for j in load(T/'key.tsv')}
held={j['ink'] for j in load(T/'held.tsv') if j['ink'] in marks}
assert len(rows)==len(forms)==len(marks)
for j in rows:
 m=marks[j['ink']]
 assert j['ink'] in words[j['word']]['ink'].split() and m['word']==int(j['word'])
 assert j['box']==' '.join(map(str,m['box']))
 assert (m['code'] or '')==j['code'] and (m['variant'] or '')==j['variant']
 assert list(map(int,j['aliases'].split()))==m['aliases']
 assert j['code'] in keys or j['status']=='open'
 assert (j['ink'] in held)==(j['status']=='open')
 j['area']='overlap' if overlap(j) else 'run extension'
 j['book']='../../parallel/index.html#'+j['scan']+'/'+str(m['panels'][0])+'/'+j['ink']
save('locations.tsv',rows)
save('runs.tsv',[{k:j[k] for k in ('scan','folio','segment','word','ink','before','after','box','status')} for j in words.values()])
save('g13.tsv',[dict(ink=j['id'],whole='G13',free_slants=j['slants'],part=j['part'],role=j['role'],code=j['code'],box=' '.join(map(str,j['box']))) for j in parts if j.get('parentGroup')=='Group 13'])
print(len(words),len(forms),len(parts),held, [m['aliases'] for m in forms if m['aliases']])
im=Image.new('RGB',(1010,4*505+3*8),'white')
for i,(n,x,y) in enumerate([(189,2006,3148),(155,1318,1329),(178,5315,1928),(178,5335,1992)]):
 with Image.open(R/S[n]['file']) as t:
  im.paste(t.crop((x,y,x+202,y+101)).resize((1010,505),Image.Resampling.NEAREST),(0,i*513))
im.save(D/'comparison.png')
for name in ['README.md','first.md']:
 if not (D/name).exists():continue
 for href in re.findall(r'\]\(([^)]+)\)',(D/name).read_text()):
  if '://' in href:continue
  path,_,frag=href.partition('#')
  assert (D/path).is_file(),href
  if frag and 'parallel/index.html' in path:
   scan,panel,ink=frag.split('/')[:3]
   assert marks[ink]['scan']==int(scan) and int(panel) in marks[ink]['panels']

from crops import *
import subprocess,json,re
assert hashlib.sha256((D/'first.md').read_bytes()).hexdigest()==(D/'first.sha256').read_text().split()[0]
T=R/'analysis/dictionary/10-review/visual/symbols/current'
def load(path):
 with path.open() as f: yield from csv.DictReader(f,delimiter='\t')
def save(path,data):
 with (D/path).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=data[0].keys(),delimiter='\t',lineterminator='\n')
  w.writeheader()
  w.writerows(data)
sources=[j for j in load(R/'analysis/grounding/sources.tsv') if j['order'] in ('161','130')]
for j in sources:
 j['file']='../'+j['file']
 assert hashlib.sha256((D/j['file']).read_bytes()).hexdigest()==j['sha256']
save('sources.tsv',sources)
raw=subprocess.check_output(['node',str(R/'analysis/parallel/inventory.cjs'),'--mode','forms','161','130'],cwd=R,text=True)
marks={str(m['id']):m for m in map(json.loads,raw.splitlines())}
wanted={str(k) for k in (13022201,16110101,16110201,16110301,16110401,16110501,16110601)}
words={j['word']:j for j in load(T/'words.tsv') if j['word'] in wanted}
assert len(words)==7
def picked(j):
 if j['word'] in words: return 'isolated'
 if j['scan']=='161':
  x,y,X,Y=map(int,j['box'].split())
  if X>600 and x<1750 and Y>50 and y<920:return 'context'
loc=[]
keys={j['code'] for j in load(T/'key.tsv')}
held={j['ink'] for j in load(T/'held.tsv')}
for j in load(T/'locations.tsv'):
 if not picked(j): continue
 m=marks[j['ink']]
 assert j['code']==m['code'] and j['code'] in keys and j['ink'] not in held
 assert not m['aliases'] and j['box']==' '.join(map(str,m['box']))
 if j['word'] in words: assert j['ink'] in words[j['word']]['ink'].split()
 j['use']=picked(j)
 j['source_group']=m.get('originalGroup','')
 j['book']='../../parallel/index.html#'+j['scan']+'/'+str(m['panels'][0])+'/'+j['ink']
 loc.append(j)
save('locations.tsv',loc)
save('runs.tsv',[{k:j[k] for k in ('scan','folio','segment','word','ink','before','after','box','rotation','status')} for j in words.values()])
def codes(w):return [marks[i]['code'] for i in words[w]['ink'].split()]
assert codes('16110201')==codes('13022201')==codes('16110301')[:-1]
print(len(loc),len([j for j in loc if j['use']=='isolated']))
for name in ['README.md','first.md']:
 if not (D/name).exists():continue
 for href in re.findall(r'\]\(([^)]+)\)',(D/name).read_text()):
  if not href.startswith('http'):assert (D/href.split('#')[0]).is_file(), href

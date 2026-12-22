"""Cross-check complete runs and the guide components of G13 against the visual book."""
import csv, subprocess, json, hashlib, re
from crops import D,R,S,Image,areas
A=R/'analysis'
T=A/'dictionary/10-review/visual/symbols/current'
def load(path):
 with path.open() as f:
  yield from csv.DictReader(f,delimiter='\t')
def save(path,data):
 with (D/path).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=data[0].keys(),delimiter='\t',lineterminator='\n')
  w.writeheader()
  w.writerows(data)
def inwindow(j):
 a,b,c,d=areas[int(j['scan'])]
 x,y,X,Y=map(int,j['box'].split())
 return X>a and x<c and Y>b and y<d
def book(mode,runs):
 raw=subprocess.check_output(['node',str(A/'parallel/inventory.cjs'),'--mode',mode,*map(str,areas)],cwd=R,text=True)
 return [j for j in map(json.loads,raw.splitlines()) if str(j['word']) in runs]
def map_all():
 assert hashlib.sha256((D/'first.md').read_bytes()).hexdigest()==(D/'first.sha256').read_text().split()[0]
 src=[j for j in load(A/'grounding/sources.tsv') if int(j['order']) in areas]
 for row in src:
  row['file']='../'+row['file']
  meta=S[int(row['order'])]
  assert hashlib.sha256((D/row['file']).read_bytes()).hexdigest()==row['sha256']==meta['sha256']
  assert row['yale_original_url']==meta['yale_original_url']
 save('sources.tsv',src)
 all_loc=[j for j in load(T/'locations.tsv') if int(j['scan']) in areas]
 runs={j['word'] for j in all_loc if inwindow(j)}
 locations=[j for j in all_loc if j['word'] in runs]
 words={j['word']:j for j in load(T/'words.tsv') if j['word'] in runs}
 forms=book('forms',runs)
 parts=book('parts',runs)
 keyed={str(j['id']):j for j in forms}
 assert len(keyed)==len(forms)==len(locations)
 held={j['ink'] for j in load(T/'held.tsv') if j['ink'] in keyed}
 keys={j['code'] for j in load(T/'key.tsv')}
 panels=list(csv.DictReader((R/'inventory/panels.csv').open()))
 for j in locations:
  m=keyed[j['ink']]
  assert j['ink'] in words[j['word']]['ink'].split() and m['word']==int(j['word'])
  assert j['box']==' '.join(map(str,m['box']))
  assert (m['code'] or '')==j['code'] and (m['variant'] or '')==j['variant']
  assert not j['aliases'] and not m['aliases'] and not j['part'] and not m['part']
  assert bool(int(j['tentative']))==m['tentative']
  assert j['code'] in keys or j['status']=='open'
  assert (j['ink'] in held)==(j['status']=='open')
  j['area']='overlap' if inwindow(j) else 'run extension'
  j['panel_folio']=[p for p in panels if p['scan']==j['scan']][max(0,m['panels'][0]-1)]['panel']
  j['original_group']=m.get('originalGroup','')
  j['book']='../../parallel/index.html#'+j['scan']+'/'+str(m['panels'][0])+'/'+j['ink']
 save('locations.tsv',locations)
 save('runs.tsv',[{k:j[k] for k in ('scan','folio','segment','word','ink','before','after','box','rotation','status')} for j in words.values()])
 expanded=[]
 for j in forms:
  if j['code']!='G13':continue
  sub=[p for p in parts if p['id']==j['id']]
  assert [p['code'] for p in sub]==['G57']+['G8']*j['slants']+['G9']
  for p in sub:
   expanded.append(dict(scan=j['scan'],word=j['word'],ink=j['id'],whole=j['code'],free_slants=j['slants'],part=p['part'],role=p.get('role',''),code=p['code'],variant=p.get('variant') or '',box=' '.join(map(str,p['box'])),tentative=int(p['tentative'])))
 save('g13.tsv',expanded)
 print('runs',len(runs),'forms',len(forms),'parts',len(parts),'open',len(held),'overlap',sum(inwindow(j) for j in locations))
 def codes(word):
  return [keyed[k]['code'] for k in words[str(word)]['ink'].split()]
 assert codes(12704701)==codes(13012801)==codes(13103801)==codes(17200405)==codes(4300301)[1:]+codes(4300302)[:2]
 return keyed
def strips():
 # Nearest-neighbour inspection strips without graphic retouching or variation in scale.
 out=Image.new('RGB',(238*5,5*126*5+4*8),'white')
 for i,(scan,x,y,turn) in enumerate([(127,1544,2820,159),(130,5467,1634,245),(131,1317,1633,90),(172,1410,701,0),(43,462,593,0)]):
  with Image.open(R/S[scan]['file']) as src:
   im=src.crop((x-130,y-130,x+130,y+130)).resize((1300,1300),Image.Resampling.NEAREST)
   out.paste(im.rotate(-turn,Image.Resampling.NEAREST).crop((55,335,1245,965)),(0,i*638))
 out.save(D/'comparison.png')
 with Image.open(R/S[43]['file']) as src:
  out=Image.new('RGB',(4*405+3*6,385),'white')
  for i,(x,y) in enumerate([(375,535),(442,537),(445,598),(611,602)]):
   im=src.crop((x-20,y-19,x+25,y+24)).resize((405,385),Image.Resampling.NEAREST)
   out.paste(im,(i*411,0))
  out.save(D/'pockets.png')
def links(data):
 for name in ('README.md','first.md'):
  path=D/name
  if not path.exists():continue
  for href in re.findall(r'\]\(([^)]+)\)',path.read_text()):
   if '://' in href:continue
   f,_,frag=href.partition('#')
   assert (D/f).is_file(),href
   if 'parallel/index.html' in f and frag:
    scan,panel,ink=frag.split('/')[:3]
    assert data[ink]['scan']==int(scan) and int(panel) in data[ink]['panels']
if __name__=='__main__':
 data=map_all()
 strips()
 links(data)

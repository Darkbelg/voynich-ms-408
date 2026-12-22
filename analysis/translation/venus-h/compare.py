"""Reconcile registered windows with the inventory and save native-scale comparisons."""
import csv, subprocess, json, hashlib, re
from collections import defaultdict
from crops import D,ROOT,SOURCES,Image

ANALYSIS=D.parents[1]
VIS=ANALYSIS/'dictionary/10-review/visual/symbols/current'
AREAS={121:(3360,530,3760,902),130:(6663,1522,6725,1623)}
def rows(name):
 with name.open() as f:
  yield from csv.DictReader(f,delimiter='\t')
def chosen(scan,box):
 if scan not in AREAS: return False
 x,y,X,Y=AREAS[scan]
 a,b,c,d=box
 return c>x and d>y and a<X and b<Y
def book(mode):
 data=subprocess.check_output(['node',str(ANALYSIS/'parallel/inventory.cjs'),'--mode',mode,'121','130'],cwd=ROOT,text=True)
 return [j for j in map(json.loads,data.splitlines()) if chosen(j['scan'],j['box'])]
def publish(name,records):
 with (D/name).open('w',newline='') as h:
  w=csv.DictWriter(h,fieldnames=records[0].keys(),delimiter='\t',lineterminator='\n')
  w.writeheader()
  w.writerows(records)
def make_table():
 assert hashlib.sha256((D/'first.md').read_bytes()).hexdigest()==(D/'first.sha256').read_text().split()[0]
 forms,parts=book('forms'),book('parts')
 assert len(forms)==38 and len(parts)==40
 byid={str(j['id']):j for j in forms}
 assert len(byid)==len(forms) and not any(j['aliases'] for j in forms)
 locs=[j for j in rows(VIS/'locations.tsv') if j['ink'] in byid]
 assert len(locs)==38
 runs={r['word']:r for r in rows(VIS/'words.tsv') if r['word'] in {str(j['word']) for j in forms}}
 assert len(runs)==11
 held={r['ink'] for r in rows(VIS/'held.tsv') if r['ink'] in byid}
 assert held=={'121083005'}
 keys={r['code'] for r in rows(VIS/'key.tsv')}
 parts_lookup=defaultdict(list)
 for p in parts:
  parts_lookup[str(p['id'])].append(p)
  assert (p['code'] or '') in keys or p['status']=='open'
 panels=list(csv.DictReader((ROOT/'inventory/panels.csv').open()))
 for v in locs:
  j=byid[v['ink']]
  r=runs[v['word']]
  assert (j['code'] or '')==v['code'] and (j['variant'] or '')==v['variant']
  assert j['box']==list(map(int,v['box'].split())) and str(j['word'])==v['word'] and v['ink'] in r['ink'].split()
  assert (j['status']=='open')==(v['ink'] in held)
  assert j['tentative']==bool(int(v['tentative'])) and j['panels']==[int(v['panels'])]
  v['panel_folio']=[p for p in panels if p['scan']==v['scan']][int(v['panels'])-1]['panel']
  for col in ('before','after','rotation'):v['run_'+col]=r[col]
  v['parts']=' | '.join(f"{p['part']} {p['code']} at {' '.join(map(str,p['box']))}" for p in parts_lookup[v['ink']] if p['part'])
  v['book']='../../parallel/index.html#'+'/'.join(v[c] for c in ('scan','panels','ink'))
 publish('locations.tsv',locs)
 sources=[r for r in rows(ANALYSIS/'grounding/sources.tsv') if int(r['order']) in AREAS]
 for r in sources:
  src=SOURCES[int(r['order'])]
  assert src['sha256']==r['sha256'] and src['yale_original_url']==r['yale_original_url']
  r['file']='../../../'+src['file']
  assert hashlib.sha256((D/r['file']).read_bytes()).hexdigest()==src['sha256']
 publish('sources.tsv',sources)
 print(len(locs),'locations across',len(runs),'runs,',len(parts),'including expanded parts')
 return byid
def plate():
 # All at eightfold native resolution. Angles here express clockwise turns.
 strips=[(121,(3660,666),4),(121,(3542,851),6),(130,(6697,1572),119)]
 im=Image.new('RGB',(140*8,(80*3+4)*8),'white')
 for i,(scan,(x,y),angle) in enumerate(strips):
  with Image.open(ROOT/SOURCES[scan]['file']) as t:
   u=t.crop((x-100,y-100,x+100,y+100)).resize((1600,1600),Image.Resampling.NEAREST)
   im.paste(u.rotate(-angle,Image.Resampling.NEAREST).crop((240,480,1360,1120)),(0,82*8*i))
 im.save(D/'comparison.png')
def links(data):
 for name in ('README.md','first.md'):
  f=D/name
  if not f.exists(): continue
  for href in re.findall(r'\]\(([^)]+)\)',f.read_text()):
   if '://' in href: continue
   fn,_,frag=href.partition('#')
   assert (D/fn).is_file(),href
   if 'parallel/index.html' in fn and frag:
    scan,panel,ink=map(int,frag.split('/'))
    assert data[str(ink)]['scan']==scan and panel in data[str(ink)]['panels']
if __name__=='__main__':
 data=make_table()
 plate()
 links(data)

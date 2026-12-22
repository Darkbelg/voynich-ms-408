"""Navigation across independently drawn selections and map windows. No automatic readings."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from build_maps import *
from retrieval.build import describe,crops,Image,np
L=D/'ledger'
maps=json.loads((D/'maps.json').read_text())
inventory=read(L/'inventory.csv',',')
status={(int(r['scan']),r['box']):r for r in inventory}
def development(n):return not any(a<=n<=a+5 for a in (37,83,127,145,178,195))
templates=[];codes=[];scans=[]
for s in read(D/'inspection/before.csv',','):
 n=int(s['scan'])
 if not development(n) or s['role'] not in ('example','variant') or n in (2,207,208):continue
 with Image.open(D/s['crop']) as im:
  if im.width<72 or im.width>380 or im.height<36 or im.height>150:continue
  feat=describe(im.convert('L'))
 if feat is None:continue
 templates.append(feat);codes.append(s['link'].split('#entry/')[1]);scans.append(n)
matrix=np.stack(templates).T
scans=np.asarray(scans)
queues=defaultdict(list)
with open(L/'suggestions.csv','w') as f:
 w=csv.writer(f);w.writerow('entry site scan box similarity map selection'.split())
 for p in pages:
  n=p['n']
  if n in (2,207,208):continue
  rs=maps[str(n)]
  use=[r for r in rs if status[n,r['id']]['coverage']=='open' and not int(status[n,r['id']]['exposure_warning'])]
  if not use:continue
  vectors=[None]*len(use)
  for i,tile in crops(p,use):
   vectors[i]=describe(tile)
  with np.errstate(all='ignore'): sims=np.stack(vectors)@matrix
  assert np.isfinite(sims).all()
  sims[:,abs(scans-n)<5]=0
  for r,vals in zip(use,sims):
   j=int(vals.argmax());score=round(float(vals[j]),4)
   if score<.83:continue
   code,i=codes[j].split('/');k=r['id']
   queues[code].append([n,k,int(i),score])
   w.writerow([code,i,n,k,score,f'../index.html#map/{n}/{k}',f'../index.html#entry/{code}/{i}'])
for rows in queues.values():rows.sort(key=lambda t:-t[-1])
(L/'suggestions.js').write_text('const suggestions='+save(queues)+';')
print(len(codes),len(queues),sum(map(len,queues.values())))

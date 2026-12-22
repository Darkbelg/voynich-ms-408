"""Preserve turns and duplicate presentations, count each unordered pair once."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from build_maps import *
T=D/'turns'
m=json.load(open(D/'maps.json'))
allboxes={(int(n),r['id']):r for n,rs in m.items() for r in rs}
def width(r):
 x,y,u,v=r.get('uv',r['b']);return u-x if r.get('turn',0)%180==0 else v-y
rows=read(T/'key.csv',',')
batch=[0,170,340,510,680,850,1010,1170,1330,1490,1646]
flag={(int(r['scan']),r['box'])for r in read(D/'ledger/inventory.csv',',') if r['exposure_warning']=='1'}
seen={}
for v,(a,b) in enumerate(zip(batch,batch[1:]),1):
 raw=read(T/f't{v}.tsv')
 assert len(raw)==b-a,(v,len(raw))
 for i,r in enumerate(raw,a+1):
  assert int(r['id'])==i and r['score'] in ('F','P','?','N') and r['condition'] in ('ok','cut','art','?') and r['visible'] and None not in r,(i,r)
  t=rows[i-1];assert int(t['id'])==i
  k,l=(int(t['scan']),t['box']),(int(t['comparison']),t['other'])
  pair=frozenset((k,l))
  t.update(r,warning=int(k in flag or l in flag),reader=v,repeat=seen.get(pair,''),span=min(width(allboxes[k]),width(allboxes[l])),left=f'../index.html#map/{k[0]}/{k[1]}',right=f'../index.html#map/{l[0]}/{l[1]}')
  seen.setdefault(pair,i)
with open(T/'observations.csv','w')as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
(T/'index.js').write_text('const turned='+save(rows)+';')
print(len(rows),len(seen),Counter(r['condition']for r in rows))
unique=[r for r in rows if not r['repeat'] and not r['warning']]
for band in ('all','long','short'):
 for high in (True,False):
  use=[r for r in unique if (band=='all' or (r['span']>=120)==(band=='long'))and (int(r['similarity'])>=8300)==high]
  print(band,high,len(use),Counter(r['score']for r in use),Counter(r['condition']for r in use if r['score']=='F'))
print('all',Counter(r['score']for r in unique))

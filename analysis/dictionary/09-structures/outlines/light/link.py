"""Locate hand-marked openings against the earlier map. Distinguish edges from cuts through a wide view."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from build_maps import *
T=Path(__file__).resolve().parent
maps=json.load(open(D/'maps.json'));rows=read(T/'decisions.csv',',')
active={(int(r['scan']),r['box']):r for r in read(D/'ledger/inventory.csv',',')}
def nearby(n,x,u,y):
 bs=[]
 for b in maps[str(n)]:
  l,t,r,d=b['b']
  if not (t<=y<=d and abs(y-(t+d)/2)<=32 and not int(active[n,b['id']]['exposure_warning'])):continue
  if min(r,u+20)<=max(l,x-20):continue
  bs.append((b['id'],l,r))
 m=[k for k,l,r in bs if l<=x-5 and r>=u+5]
 a=[k for k,l,r in bs if l<=x-5 and abs(x-r)<=12]
 b=[k for k,l,r in bs if r>=u+5 and abs(u-l)<=12]
 return m,a,b
c=Counter()
for r in rows:
 n,x,u,y=[int(r[k])for k in ('scan','x','u','y')]
 m,a,b=nearby(n,x,u,y)
 status='mixed'if m and a and b else 'inside'if m else 'edges'if a and b else 'one'if a or b else 'neither'
 r.update(state=status,spans=' '.join(m),left_edge=' '.join(a),right_edge=' '.join(b))
 c[status]+=1
print(c)
with open(T/'map.csv','w')as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
(T/'data.js').write_text('const lightGaps='+save(rows)+';')
print('shared',Counter(r['left_shared']+r['right_shared']for r in rows))

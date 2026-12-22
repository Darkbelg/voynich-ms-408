from prior import *
import csv,glob,collections
from pathlib import Path
base=Path('../plant-label-index')
def read(p,d=','):return list(csv.DictReader(open(p),delimiter=d))
def save(p,rows):
 with open(p,'w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
nodes={r['id']:dict(r,code=k) for k,r in data.items()}
edges=collections.defaultdict(dict)
for i,f in enumerate(['abcde','rs']):
 found=set()
 for stem in f:
  for row in read('responses/'+stem+'.tsv','\t'):
   x,y,t,g,a,b=row.values()
   found.add([x,y][i])
   if '-' in [x,y]: print('abstain',row);continue
   pair=data[x]['id'],data[y]['id']
   key=['part first','page first'][i]
   assert key not in edges[pair],(pair,row)
   edges[pair][key]=[t,g,a,b]
 print(len(found))
 assert found=={k for k in data if k.startswith('XY'[i])}
def grade(edge):
 p,q=[edge.get(k,['','-']) for k in ('part first','page first')]
 if p[1] in 'AB' and q[1] in 'AB':
  return 'short' if 'A' in (p[1],q[1]) and p[0]==q[0] else 'both'
 return 'one' if p[1] in 'AB' or q[1] in 'AB' else 'foil'
if __name__=='__main__':
 print(collections.Counter(map(grade,edges.values())))
 for (x,y),e in edges.items():
  if grade(e) in ['both','short'] or nodes[y]['folio'] in ['f1v','f29r']:
   print(x,nodes[y]['folio'],grade(e),[v[:2] for v in e.values()])

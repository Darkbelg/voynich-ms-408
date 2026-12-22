from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from build_maps import *
H=D/'loss/hidden'
rows=read(H/'key.csv',',')
for side,key in [('left','context'),('round','inside')]:
 for j in ('1','2'):
  rs=read(H/(side+j+'.tsv'))
  lookup={r['id']:r['score']for r in rs}
  assert len(rs)==len(lookup)==len(rows)
  for r in rows:
   r[side+j]=lookup[r[key]]
   assert r[side+j] in ('Y','N','?')
 for r in rows:r[side]=r[side+'1'] if r[side+'1']==r[side+'2'] else '?'
def overlap(r,t):
 dx=int(r['x'])-int(t['x']);dy=int(r['y'])-int(t['y'])
 return r!=t and r['scan']==t['scan'] and -52<=dy<=23 and (-97<=dx<=-40 or 41<=dx<=73)
for r in rows:
 r['shared']=int(any(overlap(r,t)for t in rows))
 r['pair']=r['left']+r['round']
with open(H/'scores.csv','w')as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
with open(H/'summary.tsv','w')as f:
 w=csv.writer(f,delimiter='\t')
 w.writerow('scan left right YY YN NY NN omitted rule yes no reverse'.split())
 for s in sorted(set(r['scan']for r in rows))+['all','isolated']:
  for a,b in ([('',''),('1','1'),('1','2'),('2','1'),('2','2')] if s=='all' else [('','')]):
   c=Counter(r['left'+a]+r['round'+b]for r in rows if s=='all' or s==r['scan'] or (s=='isolated' and not r['shared']))
   x,y,z,t=[c[k] for k in ('YY','YN','NY','NN')]
   out=[s,a or 'both',b or 'both',x,y,z,t,sum(c.values())-x-y-z-t,x+t,x+z,y+t,y+z]
   print(*out);w.writerow(out)
notes={k:{r['id']:r['note']for r in read(H/(k+'.tsv'))} for k in ('left1','left2','round1','round2')}
layout=read(A/'mapping/coverage.csv',',')
with open(H/'sites.tsv','w')as f:
 w=csv.writer(f,delimiter='\t')
 w.writerow('entry scan x0 y0 x1 y1 turn role visible neighbours position illustration caution'.split())
 for r in sorted(rows,key=lambda r:r['pair']!='YY'):
  n,x,y=[int(r[k])for k in ('scan','x','y')]
  role={'YY':'example','YN':'counter','NY':'counter','NN':'variant'}.get(r['pair'],'uncertain')
  def detail(k,j):
   return ' / '.join(r[k+i]+' '+notes[k+i][r[j]]for i in ('1','2'))
  w.writerow(['mask',n,x-140,y-88,x+73,y+30,0,role,'Oval in isolated strip · '+detail('round','inside'),'Angular head and drop at left · '+detail('left','context'),f"Row {r['row']} from bottom, pair near x{x}, y{y}",layout[n-1]['layout'],f"Masked context {r['context']}, isolated strip {r['inside']}. Y present, N absent, ? unclear. "+r['note']])

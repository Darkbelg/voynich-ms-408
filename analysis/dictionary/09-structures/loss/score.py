import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from build_maps import *
L=D/'loss'
def paired(a,b):
 rows=[read(L/s/'observations.tsv') for s in (a,b)]
 possible=[]
 for i,r in enumerate(rows[0]):
  for j,t in enumerate(rows[1]):
   x,y=[abs(int(r[k])-int(t[k]))for k in ('x','y')]
   if r['scan']==t['scan'] and x<=12 and y<=16:possible.append((x*x+y*y,i,j))
 used=[set(),set()]
 pairs=[]
 for _,i,j in sorted(possible):
  if i not in used[0] and j not in used[1]:
   used[0].add(i);used[1].add(j);pairs.append((i,j))
 print(a,b,'matched',len(pairs),'unmatched',*[len(r)-len(u)for r,u in zip(rows,used)])
 return [(rows[0][i],rows[1][j]) for i,j in sorted(pairs)]
def first():
 layout=read(A/'mapping/coverage.csv',',')
 rows=paired('a','b')
 print(Counter((a['between'],b['between'])for a,b in rows),Counter((a['loop'],b['loop'])for a,b in rows))
 with open(L/'sites.tsv','w') as f:
  o=csv.writer(f,delimiter='\t')
  o.writerow('entry scan x0 y0 x1 y1 turn role visible neighbours position illustration caution'.split())
  for r,t in rows:
   n,x,y,j=map(int,[r['scan'],r['x'],r['y'],r['shaft']])
   assert r['between']==t['between']
   role={'other':'variant','closed oval':'example','blank':'counter','unclear':'uncertain'}[r['between']]
   desc=f"Angular head and drop at {x}. First high shaft near {j}. Between them · {r['between']}."
   o.writerow(['drop',n,x-35,y-75,j+153,y+61,0,role,desc,'A · '+r['note']+' B · '+t['note'],f"Row {r['row']} · {r['position']} / {t['position']}",layout[n-1]['layout'],f"Selected by flanks, middle visible. Narrow loop A / B · {r['loop']} / {t['loop']}. Inspect both adjacent rows."])
def second():
 rows=paired('c','d')
 with open(L/'contrast.csv','w') as f:
  w=csv.writer(f);w.writerow('scan rowA rowB xA yA xB yB ovalA ovalB dropA dropB decision'.split())
  counts=defaultdict(Counter)
  for r,t in rows:
   s=r['scan'];k='?'
   if all(r[a]==t[a] and r[a] in ('Y','N')for a in ('oval','drop')):k=r['drop']+r['oval']
   counts[s][k]+=1
   w.writerow([s,r['row'],t['row'],r['x'],r['y'],t['x'],t['y'],r['oval'],t['oval'],r['drop'],t['drop'],k])
  print(dict(counts),sum(counts.values(),Counter()))
if __name__=='__main__':(second if 'contrast' in sys.argv else first)()

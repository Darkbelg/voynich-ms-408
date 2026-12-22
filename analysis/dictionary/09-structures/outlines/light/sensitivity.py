"""Descriptive checks on reuse and distance from earlier map cuts. Follow-up only."""
import csv
from collections import defaultdict, Counter
from pathlib import Path
T=Path(__file__).resolve().parent
rows=list(csv.DictReader(open(T/'map.csv')))
def trial(rs,i,j):
 a,b=rs[i],rs[j]
 z=int(a['right_shared']=='A')-int(b['right_shared']=='A')
 return [a['scan'],a['row'],a['site'],b['site'],z,a['link'],b['link']]
groups=defaultdict(list)
for r in rows:
 groups[r['scan'],r['row']].append(r)
for k in ('edges','inside','one','neither'):
 print(k,Counter(r['left_shared']+r['right_shared']for r in rows if r['state']==k))
with open(T/'nearest.csv','w')as f:
 w=csv.writer(f);w.writerow('scan row fall rise margin fall_view rise_view'.split())
 c=Counter();scans=defaultdict(Counter)
 for k,rs in groups.items():
  F=[i for i,r in enumerate(rs)if r['left_shared']=='F'and r['right_shared']!='?']
  R=[i for i,r in enumerate(rs)if r['left_shared']=='R'and r['right_shared']!='?']
  edges=sorted((abs(int(rs[i]['width'])-int(rs[j]['width'])),abs(i-j),i,j)for i in F for j in R)
  used=set()
  for diff,apart,i,j in edges:
   if i in used or j in used:continue
   used.update((i,j))
   v=trial(rs,i,j);w.writerow(v);c[v[4]]+=1;scans[k[0]][v[4]]+=1
 print('nearest',c,dict(scans))

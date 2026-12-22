from prepare import *
from collections import Counter,defaultdict
assigned=defaultdict(list)
for a in rows('assignment.csv'):assigned['r'+a['reader']].append(int(a['scan']))
for d,seq in assigned.items():
 for b in ('','batch2','batch3'):
  p=Path(d)/b
  if not (p/'spans.tsv').exists():continue
  rr=list(csv.DictReader(open(p/'spans.tsv'),delimiter='\t'));print(p,len(rr),set(r.get('gap_px') for r in rr),set(r['line'] for r in rr))
  for r in rr:
   s=int(r['scan']);assert s in seq
   if len(r)!=13 or None in r.values() or r['reader']!=d or (r['panel']!=panels[s] and str(p)!='r04') or not (0<=int(r['x0'])<int(r['x1'])<=int(index[s]['width']) and 0<=int(r['y0'])<int(r['y1'])<=int(index[s]['height'])):print('review',r)
  if (p/'coverage.csv').exists():
   cv=rows(p/'coverage.csv')
   if [int(r['scan']) for r in cv]!=seq or any(len(r)!=3 or None in r.values() for r in cv):print('cover',p,cv[:1])

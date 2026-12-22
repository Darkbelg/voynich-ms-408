"""Small inspection register. Join rows by ID, never by file ordering."""
import csv
from collections import Counter
def table(path): return list(csv.DictReader(open(path),delimiter='\t' if path.endswith('tsv') else ','))
orig=table('origins.csv');spans=table('spans.tsv');evidence={r['row']:r for r in table('support.csv')};runs=table('runs.csv')
with open('single-runs.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=list(runs[0]));w.writeheader()
 for r in runs:
  if all(not evidence[j]['opposite_rows'] for j in r['span_rows'].split()):w.writerow(r)
with open('seam-links.csv','w') as f:
 w=csv.writer(f);w.writerow(['location','reader','panel','overlapping_span_rows','lead_context'])
 for m in table('seams.csv'):
  l,t,u,v=map(int,[m[q] for q in ('x0','y0','x1','y1')])
  for reader in ['09','10']:
   for p in (m['top_panel'],m['base_panel']):
    hits=[]
    for j,r in enumerate(spans,2):
     if r['panel']!=p or r['reader']!=reader:continue
     x,y,X,Y=[int(r[q]) for q in ('x0','y0','x1','y1')]
     if x<u and l<X and t<Y and y<v:hits.append(str(j))
    w.writerow([m['id'],reader,p,' '.join(hits),m['context']])
print(Counter(r['batch'] for r in orig))
print(len([r for r in spans if r['gap_px']]),len([r for r in spans if r['status']=='uncertain']))
print(Counter(r['status'] for r in spans))
print('missing row contacts at seam',[(r['location'],r['reader'],r['panel']) for r in table('seam-links.csv') if not r['overlapping_span_rows']])

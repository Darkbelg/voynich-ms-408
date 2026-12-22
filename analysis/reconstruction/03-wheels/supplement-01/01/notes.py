import csv,sys
k=sys.argv[1]
runs={}
for r in csv.DictReader(open(k+'.tsv'),delimiter='\t'):
 runs.setdefault(r['line'],[]).append(list(map(int,[r[x] for x in ('x0','y0','x1','y1')])))
with open(k+'.md','a') as f:
 for l,a in runs.items():
  print('-',l,'box',tuple(h(t) for h,t in zip((min,min,max,max),zip(*a))),'first and last x',a[0][0],a[-1][2],file=f)

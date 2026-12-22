import csv,sys,re
rows=list(csv.DictReader(open('./analysis/herbal-index/plants.tsv'),delimiter='\t'))
print(rows[0].keys())
def show(r): print(' | '.join(f'{k}={v}' for k,v in r.items() if v)); print()
if sys.argv[1]=='-i':
  for i in sys.argv[2:]:
    for r in rows:
      if r['id']==i: show(r)
else:
  p=re.compile(sys.argv[1],re.I)
  for r in rows:
    if p.search(' '.join(str(v) for v in r.values())): show(r)

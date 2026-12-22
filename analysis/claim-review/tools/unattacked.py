import csv,glob
from pathlib import Path
A=Path(__file__).resolve().parents[1]; rd=lambda p:list(csv.DictReader(open(p),delimiter='\t',quoting=csv.QUOTE_NONE))
C={r['id']:r for r in rd(A/'design/claims.tsv')}; X={r['id'] for p in glob.glob(str(A/'challenges/*.tsv')) for r in rd(p)}
for r in rd(A/'results/final.tsv'):
    if r['verdict'] in ('Supported','Ruled out') and r['id'] not in X: print(r['id'],r['verdict'],r['confidence'],'|',C[r['id']]['claim'][:170])

from pathlib import Path
from collections import Counter
import csv
root=Path(__file__).parent
def read(n):
 with (root/n).open() as f:
  rows=list(csv.DictReader(f,delimiter='\t'))
 assert len(rows)==80 and sorted(int(r['card']) for r in rows)==list(range(1,81))
 return {int(r['card']):r for r in rows}
sel=read('selection.tsv')
a,b=[read('reader'+k+'.tsv') for k in 'AB']
with (root/'decoded.tsv').open('w') as f:
 writer=csv.writer(f,delimiter='\t',lineterminator='\n'); writer.writerow('card scan wheel ray feature A B both'.split())
 rows=[]
 for i,s in sel.items():
  for feature in 'POD':
   x,y=[r[i][feature][::-1] if int(s['extra']) else r[i][feature] for r in (a,b)]
   assert all(len(v)==2 and not set(v)-set('01?') for v in (x,y))
   row=[i,s['scan'],s['wheel'],s['ray'],feature,x,y,x if x==y and '?' not in x else '??']
   rows.append(row);writer.writerow(row)
with (root/'scores.tsv').open('w') as f:
 writer=csv.writer(f,delimiter='\t',lineterminator='\n')
 writer.writerow('reader feature unit slots eligible abstain bitBet bitReverse bitNeither bitBoth exactBet exactReverse exactNeither exactBoth unilateral'.split())
 for j,reader in enumerate(['both','A','B']):
  for feat in 'POD':
   for unit in ['all',*map(str,range(127,133)),*'ABCDEFGHIJ']:
    c=Counter(row[[7,5,6][j]] for row in rows if row[4]==feat and unit in ('all',row[1],row[2]))
    total=sum(c.values())
    bet='01' if feat=='D' else '10'
    options=[bet,bet[::-1],'00','11']
    exact=[c[s] for s in options]
    bits=[sum(c[s]*((s[0]==t[0])+(s[1]==t[1])) for s in options) for t in options]
    writer.writerow([reader,feat,unit,total,sum(exact),total-sum(exact),*bits,*exact,sum(exact[:2])])

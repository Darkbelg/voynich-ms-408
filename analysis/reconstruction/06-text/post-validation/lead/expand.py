from pathlib import Path
import csv,re
here=Path(__file__).parent
with (here/'spans.tsv').open('w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 w.writerow('scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status'.split())
 for s,p in [(187,'105r'),(188,'105v')]:
  for raw in (here/f'{s}.raw').read_text().splitlines():
   n,y,Y,x,*tokens=raw.split()
   for i,z in enumerate(tokens,1):
    X,ink=re.fullmatch(r'(\d+)(\D+)',z).groups()
    assert int(x)<int(X) and int(y)<int(Y),raw
    w.writerow([s,p,'lead',n,i,x,y,X,Y,ink,'','','lead-sketch' if n.isnumeric() else 'lead-other'])
    x=X

"""Supply readers only with location and geometry. No marks, readings or gap widths."""
import json,csv
from pathlib import Path
from itertools import groupby
here=Path(__file__).parent
pages=json.loads((here.parents[1]/'readings.js').read_text().split('=',1)[1].rstrip(';\n'))['pages']
for scan,first,n in [(39,1,6),(119,1,6),(146,1,7),(191,1,10),(131,1,2),(175,1,6)]:
 p=pages[scan-1]
 with (here/f'{scan}.tsv').open('w') as f:
  write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
  write(['scan','row','kind','segment','ink','x_center','y_center'])
  for row,kind,rr in p['lines']:
   if kind=='label' or not first<=row<first+n:continue
   for seg,rs in groupby(rr,key=lambda r:r[1]):
    for ink,ms in groupby((m for r in rs for m in r[5]),key=lambda m:m[0]):
     boxes=[m[5] for m in ms]
     write([scan,row,kind,seg,ink,*[int((min(b[i] for b in boxes)+max(b[i+2] for b in boxes))/2) for i in [0,1]]])

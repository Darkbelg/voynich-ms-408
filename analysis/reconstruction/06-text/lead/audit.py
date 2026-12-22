from sources import *
from collections import Counter
import glob
for p in sorted(glob.glob('readers/**/spans.tsv',recursive=True)):
 with open(p) as f:
    data=csv.DictReader(f,delimiter='\t')
    seen=set()
    for r in data:
        s=int(r['scan'])
        x,y,X,Y=map(lambda k:int(r[k]),'x0 y0 x1 y1'.split())
        idx=index[s]
        k=s,r['line'],r['order']
        if not (0<=x<X<=int(idx['width']) and 0<=y<Y<=int(idx['height'])) or k in seen or r['panel'] not in [t['panel'] for t in panels if int(t['scan'])==s] or r['observed'][:1].isdigit() or (s==186 and X>2590 or s==191 and x<150):print(p,data.line_num,' '.join(r.values())[:190])
        seen.add(k)

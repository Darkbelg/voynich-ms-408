"""Convert the lead's manual location shorthand to native short boxes. No cuts inferred."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from sources import *
data=[]
for row in Path('lead/trace.txt').read_text().splitlines():
    if not row:continue
    if row.startswith('@'):
        s,panel,run=row[1:].split()
        i=0
        continue
    i+=1
    x,y,u,v,description=row.split(' ',4)
    seen,_,a=description.partition('|')
    o,_,gap=seen.partition('~')
    data.append([s,panel,'lead',run,i,x,y,u,v,o,a,gap,'visual'])
write('lead/trace.tsv','scan panel reader line order x0 y0 x1 y1 observed alternatives gap_px status',data)
from collections import defaultdict
groups=defaultdict(list)
for s,p,r,k,i,x,y,u,v,*rest in data:
    groups[s,p,k].append(tuple(map(int,(x,y,u,v))))
out=[]
for k,bs in groups.items():
    x,y,u,v=zip(*bs)
    out.append([*k,len(bs),min(x),min(y),max(u),max(v),*bs[0],*bs[-1]])
write('lead/runs.tsv','scan panel line spans x0 y0 x1 y1 first_x0 first_y0 first_x1 first_y1 last_x0 last_y0 last_x1 last_y1',out)

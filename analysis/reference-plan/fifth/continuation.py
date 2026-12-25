"""One horizontal line per observation window. Overlaps kept for audit."""
from pathlib import Path
import sys,csv
from collections import Counter
d=Path(__file__).resolve().parent
a=d.parents[1]
sys.path.insert(0,str(a/'translation'))
import corpus as c
B=c.pages()
def table(p,rows,h):
    with open(d/p,'w') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n'); w.writerow(h.split()); w.writerows(rows)
def count(r,t):
    if len(r)<3 or not all(q.certain for q in r):return
    if r[1].base!='G3':return
    if t and r[0].base not in ('G75','G87'):return
    n=0
    for m in r[2:]:
        if m.base!='G296':return n
        n+=1
def seq(r):return ' '.join(c.seq(r))
def search(t,skip):
    for scan,ll in B.items():
        for l in ll:
            if not l or l[0].kind!='line': continue
            units=list(c.units([l]))
            rows=[(i,r,count(r,t)) for i,r in enumerate(units)]
            if skip:rows=[r for r in rows if r[2]!=None]
            for i in range(len(rows)-3):
                x=rows[i:i+4]
                if any(v==None for k,r,v in x) or len({m.seg for k,r,v in x for m in r})!=1:continue
                yield x
fwd=[(0,1,2,3),(1,2,3,0),(2,3,0,1),(3,0,1,2)]
rev=[tuple(reversed(f)) for f in fwd]
out=[];interesting=[]
for t in [1,0]:
    for skip in [0,1]:
        counts=Counter();templates=Counter()
        for x in search(t,skip):
            ns=tuple(v for k,r,v in x);counts[ns]+=1
            base=tuple(r[0].base for k,r,v in x)
            if base==('G87','G87','G87','G75'):templates[ns]+=1
            if set(ns)=={0,1,2,3} or ns[:3]==(0,1,2):
                start=x[0][1][0]
                interesting.append([t,skip,start.scan,start.line,' '.join(str(v) for v in ns), ' | '.join(c.addr(r) for k,r,v in x), ' | '.join(seq(r) for k,r,v in x), ' | '.join(c.boxes(r) for k,r,v in x)])
        out.append([t,skip,sum(counts.values()),sum(v for k,v in counts.items() if set(k)=={0,1,2,3}),counts[fwd[0]],counts[fwd[-1]],sum(counts[k] for k in fwd),sum(counts[k] for k in rev),sum(templates.values()),templates[fwd[0]],sum(v for k,v in counts.items() if k[:3]==(0,1,2))])
table('windows.tsv',interesting,'ring_or_curl skipping scan line counts ink assignments box')
table('order.tsv',out,'ring_or_curl skipping windows all_four zero_first three_first clockwise reverse same_openings exact_template after_012')

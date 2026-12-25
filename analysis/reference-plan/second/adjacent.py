"""Exploratory same-scan check. Running the context module also rebuilds its tables."""
from pathlib import Path
from collections import defaultdict, Counter
import csv,random,statistics as st,runpy
here=Path(__file__).resolve().parent
c=runpy.run_path(str(here/'context/check.py'))
seq,place,ink=c['seq'],c['place'],c['ink']
table=defaultdict(set)
for j in c['ends']:
    n,_,l=place(j)
    table[n,seq[j]].add(l)
rng=random.Random(4081224)
scores=[]
summary=[]
observed=[]
for drop in (True,False):
    pairs=[(w,v) for w,v in c['pairs'] if (seq[w][-1]=='G75')==drop]
    data=[(place(w)[0],place(w)[2],seq[w][:-1] if drop else seq[w],seq[v]) for w,v in pairs]
    for both in (False,True):
        groups=defaultdict(list)
        for i,(n,l,a,b) in enumerate(data):
            groups[n,len(b),len(a) if both else None].append(i)
        # Keep the location of the first component fixed and permute the identity of the next component.
        hits=[set() for _ in pairs]
        for g in groups.values():
            possible={data[i][3] for i in g}
            for i in g:
                n,l,a,b=data[i]
                hits[i]={x for x in possible if table.get((n,a+x),set())-{l}}
        if not both:
            for i,(w,v) in enumerate(pairs):
                n,l,a,b=data[i]
                if b in hits[i]:observed.append([int(drop),n,l,ink(w),ink(v),len(a),len(b)])
        sets=[(g,[data[i][3] for i in g]) for g in groups.values() if any(hits[i] for i in g)]
        movable=sum(len(g) for g in groups.values() if len({data[i][3] for i in g})>1)
        draws=[]
        for t in range(2000):
            trials=[]
            for g,items in sets:
                if t:rng.shuffle(items)
                trials.extend(i for i,b in zip(g,items) if b in hits[i])
            result=(len(trials),len({data[i][0] for i in trials}))
            draws.append(result)
            scores.append([int(drop),int(both),t,*result])
        for k,key in enumerate(('sites','scans')):
            baseline=draws[0][k]
            values=sorted(d[k] for d in draws[1:])
            summary.append([int(drop),int(both),key,len(pairs),movable,baseline,st.median(values),values[49],values[1949],sum(x>=baseline for x in values)])
assert len([i for i in observed if i[0]])==9
for name,cols,rows in [('sample','omit scan row left_ink right_ink left_base_length right_length',observed),('draws','omit both_lengths trial sites scans',scores),('adjacent','omit both_lengths unit pairs movable observed median p025 p975 at_least_observed',summary)]:
    with (here/(name+'.tsv')).open('w',newline='') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(cols.split())
        out.writerows(rows)

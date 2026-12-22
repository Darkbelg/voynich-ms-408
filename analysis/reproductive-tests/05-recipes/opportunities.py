"""How much order information could the catalogue supply, even with arbitrary placement?"""
import csv,itertools
from collections import defaultdict
with open('cases.txt') as f:cases=dict(line.strip().split(' ',1) for line in list(f)[:11])
with open('hits.csv') as f:hits=list(csv.DictReader(f))
with open('rows.csv') as f:rows=list(csv.DictReader(f))
n=len(rows)
edges=n-len(set(r['row'] for r in rows))
with open('opportunities.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['mode','case','links','available_links','available_triples','expected_pairs_random_positions'])
    for mode in ('lead','both','wide'):
        pool=defaultdict(set)
        for h in hits:
            if h['mode']==mode and h['position'].startswith('#'):pool[h['ingredient']].add(h['position'])
        for k,s in cases.items():
            present=[];triples=[];pairs=set();count=0
            for group in s.split(';'):
                l=group.split()
                for a,b in zip(l,l[1:]):
                    count+=1
                    options={(i,j) for i in pool[a] for j in pool[b] if i!=j}
                    if options:present.append(a+'-'+b)
                    pairs.update(options)
                for seq in zip(l,l[1:],l[2:]):
                    if any(len(set(t))==3 for t in itertools.product(*(pool[v] for v in seq))):triples.append('-'.join(seq))
            w.writerow([mode,k,count,' '.join(present),' '.join(triples),edges*len(pairs)/(n*(n-1))])

"""Descriptive row distances, inspected only after noticing a spacing of seven."""
from reversal import triples,L,X,Z,Counter,defaultdict,save
from itertools import combinations
tab=defaultdict(list)
for n,row,a,x,z,start,stop in triples('book'):
    if len({a,x,z})==3:tab[n,a,x,z].append((int(row),start,stop))
out=[]
for (n,a,x,z),d in tab.items():
    for (r,first,_),(s,second,_) in combinations(sorted(d),2):
        if r==s:continue
        out.append(dict(scan=n,left=a,middle=x,right=z,row1=r,row2=s,first=first,second=second,distance=s-r,
                        focal=int(a==L and {x,z}=={X,Z})))
save('spacing.tsv',out)
print(len(out),Counter(r['distance'] for r in out if not r['focal']).most_common(15))
from test import layout,marks
checks=[]
for n,k in [(139,7),(153,3),(142,7)]:
    rows=layout[str(n)]['rows']
    for i in range(k,len(rows)+1,7):
        line=' '.join(''.join(z[5] if '1' not in (z[6],z[11]) else '?' for z in marks[w]) for w in rows[str(i)])
        checks.append(dict(scan=n,row=i,line=line))
save('spacing-rows.tsv',checks)

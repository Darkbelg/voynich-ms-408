"""Exploratory. Match the precise rest of each run, with named variants intact."""
from geometry import *
from corpus import units,addr,seq
from collections import Counter,defaultdict
P=pages()
data=[]
for part in ['explore','held','late']:
    for a in rows(D/(part+'-ink.tsv')):
        if int(a['scan']) in {165,171}:continue
        if a['plant']!='1' or a['side']!='after' or a['mode']!='width' or a['base'] not in ['G75','G3']: continue
        row=next(l for l in P[int(a['scan'])] if l and l[0].line==int(a['row']))
        pos=int(a['num'])
        assert row[pos].ink==int(a['ink'])
        u=next(units([row[pos:]]))
        if not all(t.certain for t in u):continue
        curl=int(u[0].base=='G75')
        if len(u)<=curl or u[curl].base!='G3':continue
        data.append(dict(sample=part,scan=a['scan'],row=a['row'],no=a['no'],role=a['role'],curl=curl,ink=addr(u),rest=seq(u[curl:])))
freq=defaultdict(Counter)
for i in data:
    freq[i['rest']][(i['role'],i['curl'])]+=1
for i in data:
    for r in ['plant','ordinary','edge']:
        for c in [0,1]:i[r+str(c)]=freq[i['rest']][(r,c)]
    del i['rest']
save('same.tsv',data)
for i in ['plant','ordinary','edge']:
    d=[x for x in data if x['role']==i and x['plant0']+x['plant1'] and x['ordinary0']+x['ordinary1']]
    print(i,len(d),sum(x['curl'] for x in d))
counts=[]
for role in ('plant','ordinary','edge'):
    members=[i for i in data if i['role']==role and i['plant0']+i['plant1'] and i['ordinary0']+i['ordinary1']]
    counts.append(dict(role=role,n=len(members),curl=sum(i['curl'] for i in members)))
save('shared.tsv',counts)

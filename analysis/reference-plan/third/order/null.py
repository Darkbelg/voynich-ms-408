"""Measure selection effects for the exploratory same-line recurrence."""
from orders import *
from random import Random
Q=queries['curl3']
pairs_ab=[(a,b) for a,b in combinations(sorted(Q),2) if int(own[b][1:])==int(own[a][1:])+1 and blocks[own[a]]['panel']==blocks[own[b]]['panel']]
lines=defaultdict(list)
for v,b in blocks.items():
    for line in pp[int(b['scan'])]:
        if line[0].kind!='line' or not int(b['first'])<=line[0].line<=int(b['last']): continue
        available=set()
        for run in book.units([line]):
            if all(m.certain and m.word not in ban for m in run):
                available.add(book.seq(run,False))
        lines[v].append(available)
def shared(choices):
    return {v:{(x,y) for row in rows for x,y in product(row,repeat=2) if x!=y and choices(x) and choices(y)} for v,rows in lines.items()}
def masks(S):
    return {(a,b):S[own[a]]&S[own[b]] for a,b in pairs_ab}
previous=[]
for rule in ('any','curl4','predictions'):
    eligible=shared({'any':lambda x:True,'curl4':lambda x:len(x)==4 and x[-1]=='G75','predictions':lambda x:x in Q.values()}[rule])
    vs=sorted(blocks)
    print(rule,'any common pair over adjacent mapped blocks')
    for v,w in zip(vs,vs[1:]):
        if int(w[1:])==int(v[1:])+1 and blocks[v]['panel']==blocks[w]['panel'] :
            previous.append(dict(rule=rule,earlier=v,later=w,pairs=len(eligible[v]&eligible[w])//2))
out('same_line',previous)
S=masks(eligible)
print('possible pairs',len(pairs_ab),sum(len(s)>0 for s in S.values()))
res=[]
for trial in ('all','scan','panel','same length','same block','same band'):
    by=defaultdict(list)
    for k in Q:
        key={'all':1,'scan':blocks[own[k]]['scan'],'panel':blocks[own[k]]['panel'],'same length':len(Q[k]),'same block':own[k],'same band':slots[k]['band']}[trial]
        by[key].append(k)
    cases=[(a,b,z) for (a,b),z in S.items() if z]
    possible=[(v,[Q[k] for k in v]) for v in by.values() if len(v)>1 and any(x in (a,b) for x in v for a,b,z in cases)]
    hits_=0; rng=Random(3532); times=19999
    sham=Q.copy()
    for _ in range(times):
        for v,choices in possible:
            rng.shuffle(choices)
            sham.update(zip(v,choices))
        hits_+=any((sham[a],sham[b]) in z for a,b,z in cases)
    res.append(dict(move=trial,hits=hits_,trials=times))
out('shuffle',res)

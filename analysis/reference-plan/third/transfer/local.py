"""Exploratory check on scan 181 after seeing two shared lines."""
from predict import *
from math import comb, prod
p='f102v2'
first,second='F222','F231'
cues={k:base[k][:3]+('G75',) for k in (first,second)}
eligible=[]
for v,q,line,firm,mm in all_runs:
    if q!=p or len(mm)!=4 or mm[-1].base!='G75':continue
    w=words[mm[0].word]
    cue=next((k for k in cues if cues[k]==b.seq(mm,False)),'')
    eligible.append(dict(line=line,block=v,ink=b.addr(mm),box=b.boxes(mm),firm=int(firm),edge='first' if w['before']=='start' else 'last' if w['after']=='end' else 'internal',head=mm[0].base,cue=cue))
save('sites',eligible)
print('eligible',len(eligible),co.Counter(r['cue'] for r in eligible))
tests=[]
def select(group):
    ix=[i for i in group]
    c=co.Counter(eligible[i]['cue'] for i in ix)
    for a in it.combinations(ix,c[first]):
        for d in it.combinations([i for i in ix if i not in a],c[second]):
            yield a,d
for fields in [(),('block',),('edge',),('block','edge'),('block','edge','firm'),('head',),('head','edge'),('block','head','edge')]:
    strata=co.defaultdict(list)
    for i,r in enumerate(eligible): strata[tuple(r[x] for x in fields)].append(i)
    nums=co.Counter()
    total=0
    for assignment in it.product(*(select(g) for g in strata.values())):
        aa={eligible[i]['line'] for x,y in assignment for i in x}
        zz={eligible[i]['line'] for x,y in assignment for i in y}
        shared=aa&zz
        nums['one']+=bool(shared)
        nums['two']+=len(shared)>1
        nums['both']+=any(x<=7 for x in shared) and any(x>7 for x in shared)
        total+=1
    tests.append(dict(strata=join(fields) or 'panel',sites=len(eligible),assignments=total,at_least_one=nums['one'],two_lines=nums['two'],both_blocks=nums['both'],proportion=round(nums['both']/total,5)))
save('local',tests)

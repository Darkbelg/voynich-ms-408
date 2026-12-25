"""Exploratory test for a removable initial curl. Retain every site, including singletons and failures."""
from geometry import *
from collections import defaultdict, Counter
from corpus import units,addr,seq,boxes
usable={int(r['no']) for d in ('explore','held') for r in rows(D/(d+'-rows.tsv')) if r['plant']=='1' and r['mode']=='width' and r['side']=='after' and r['target']=='G75'}
P=pages()
banks=defaultdict(list)
for s in range(4,113):
    for line in P[s]:
        if not line or line[0].kind!='line': continue
        for _,frag in itertools.groupby(line,key=lambda m:m.seg):
            aa=list(units([list(frag)]))
            for i,b in enumerate(aa):
                for size in (1,2,3):
                    sample=aa[i:i+size]
                    if len(sample)==size and all(m.certain for q in sample for m in q):
                        banks[tuple(seq(q) for q in sample)].append((s,addr(sum(sample,[])),boxes(sum(sample,[]))))
res=[]
pairs=[]
for n,(s,a,j,gap,y,xmin,xmax) in enumerate(sites(),1):
    if n not in usable:continue
    left=list(units([a[:j]]))[-1]
    right=list(units([a[j:]]))
    curl=right[0];rest=curl[1:]
    nxt=right[1] if len(right)>1 and right[1][0].seg==a[j].seg else []
    near=a[j+1].box[0]-a[j].box[2]
    r=dict(no=n,scan=s,folio=sources[s]['yale_label'],row=a[0].line,left=addr(left),right=addr(curl),following_ink=addr(nxt),gap_after=near,resumed_length=len(curl),next_code=a[j+1].strict,left_end=a[j-1].strict)
    for name,q in [('short',[curl]),('bare',[rest]),('preceding',[left,rest]),('following',[rest,nxt]),('both',[left,rest,nxt]),('intact_previous',[left,curl]),('intact_following',[curl,nxt]),('intact_both',[left,curl,nxt])]:
        if not all(q) or not all(m.certain for z in q for m in z):
            r[name]='';continue
        potential=[v for v in banks[tuple(seq(z) for z in q)] if (v[0]+1)//2!=(s+1)//2]
        r[name]=len(potential)
        if name not in ('short','bare'):
            for t,loc,box in potential:pairs.append(dict(no=n,kind=name,scan=t,folio=sources[t]['yale_label'],inks=loc,box=box))
    res.append(r)
save('restarts.tsv',res)
save('parallels.tsv',pairs)
print('Rows',len(res),'next_code',Counter(r['next_code'] for r in res),'left_end',Counter(r['left_end'] for r in res))
for name in ['short','bare','preceding','following','both','intact_previous','intact_following','intact_both']:
    print(name,sum(r[name]!='' for r in res),sum(bool(r[name]) for r in res))
print('Gap after 20+',sum(r['gap_after']>=20 for r in res),'isolated',sum(r['resumed_length']==1 for r in res))

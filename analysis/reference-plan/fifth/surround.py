"""Ask what the ink before and after the cups would predict outside the wheel."""
from pathlib import Path
from collections import Counter
import csv,sys
d=Path(__file__).resolve().parent
sys.path.insert(0,str(d.parents[1]/'translation'))
import corpus as c
B=c.pages()
def decompose(r):
    if len(r)<3 or not all(m.certain for m in r) or r[1].base!='G3':return
    if r[0].base not in ('G75','G87'):return
    n=0
    for m in r[2:]:
        if m.base!='G296':return r[0].base,c.seq(r[n+2:],False),n
        n+=1
def save(p,rows,h):
    with open(d/p,'w') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n');out.writerow(h.split());out.writerows(rows)
probes={r[0].ink:decompose(r) for r in c.units(B[124]) if r[0].seg in (32,36,40,44)}
assert len(probes)==4
allrows=[];cases=[]
for scan,ll in B.items():
    if scan==124:continue
    for r in c.units(ll):
        if r[0].kind!='line' or not r[0].before or not r[-1].after:continue
        outcome=decompose(r)
        if not outcome:continue
        p,s,n=outcome
        cases.append((p,s,n))
        allrows.append([p,' '.join(s),n,scan,r[0].line,c.addr(r),' '.join(c.seq(r)),c.boxes(r)])
save('ordinary.tsv',allrows,'before after cups scan line ink assignments box')
out=[]
for target,(p,s,n) in probes.items():
    for k in ('whole','next','opening'):
        hits=Counter(v for first,rest,v in cases if p==first and (k=='opening' or rest==s or k=='next' and rest[0]==s[0]))
        out.append([target,n,k,len(hits),sum(hits.values()),*[hits[j] for j in range(4)],sum(v for j,v in hits.items() if j>3)])
save('surround.tsv',out,'start actual kept distinct total zero one two three more')
follow=[];counts=[]
for mode in ['index','trial']:
    pairs=[]
    for scan,ll in B.items():
        if scan in (124,138): continue
        for line in ll:
            if not line or line[0].kind!='line':continue
            groups=list(c.units([line],mode))
            for x,y in zip(groups,groups[1:]):
                if x[0].seg!=y[-1].seg:continue
                if mode=='index' and not (x[0].before and y[-1].after):continue
                def use(r):
                    t=decompose(r)
                    if t and t[0]=='G87' and t[1]==('G64','G75') and t[2] in (1,2):return t[2]
                j,k=use(x),use(y)
                if j and k:
                    pairs.append((j,k,scan,x[0].line))
                    follow.append([mode,scan,x[0].line,j,k,c.addr(x),c.addr(y),c.boxes(x+y)])
    for i in [1,2]:
        for j in [1,2]:
            aa=[(s,l) for x,y,s,l in pairs if (x,y)==(i,j)]
            counts.append([mode,i,j,len(aa),len(set(aa)),len(set(s for s,l in aa))])
save('follow.tsv',follow,'mode scan line first next ink1 ink2 box')
save('pairs.tsv',counts,'mode first next pairs lines scans')

"""Measure complete, adjacent indexed groups on a single row. No photographic judgments."""
from collections import Counter, defaultdict
from itertools import permutations, product
from pathlib import Path
import csv,sys
D=Path(__file__).resolve().parent
A=D.parents[2]
sys.path.insert(0,str(A/'translation'))
import corpus as c
book=c.pages()
words={int(w['word']):w for w in c.rows(c.VIS/'words.tsv')}
pref=((),('G87',),('G1','G87'))
long=('G57','G63')
short=('G75',)
def form(w,strict,exchange):
    if not all(m.certain for m in w):return None
    s=c.seq(w,strict)
    if exchange and s[-2:]==long:s=s[:-2]+short
    return s
def code(seq):
    return ''.join(map(str,seq))
def save(name,rows):
    with (D/(name+'.tsv')).open('w',newline='') as f:
        out=csv.DictWriter(f, fieldnames=list(rows[0]), delimiter='\t',lineterminator='\n')
        out.writeheader()
        out.writerows(rows)
def firm(w):return 'possible' not in (words[w[0].word]['before'],words[w[0].word]['after'])
observed=[]
rows=[]
success=[]
for method in ('strict','pooled','trial','exchange','firm'):
    mode='trial' if method=='trial' else 'index'
    stats=defaultdict(Counter)
    exp=defaultdict(Counter)
    for scan,ll in book.items():
        for line in ll:
            runs=list(c.units([line],mode))
            n=len(runs)
            lookup=defaultdict(list)
            for i,w in enumerate(runs):
                val=form(w,method!='pooled',method=='exchange')
                if val and (method!='firm' or firm(w)):lookup[val].append(i)
            for core in sorted({s[len(p):] for s in lookup for p in pref if s[:len(p)] == p and len(s)>len(p)}):
                poss=[lookup.get(p+core,[]) for p in pref]
                if not any(poss[1:]):continue
                for l in (2,3):
                    if l==3 and not all(poss):continue
                    if n<l:continue
                    for p in permutations(range(3),l):
                        combos=1
                        for q in p:combos*=len(poss[q])
                        if not combos:continue
                        for scope in (['all','other'] if scan not in (194,195) else ['all']):
                            k=(scope,code(p))
                            exp[k]['rows']+=1
                            exp[k]['shuffle']+=combos/n/(n-1 if l==3 else 1)
                            if len(core)>=3:exp[k]['shuffle3']+=combos/n/(n-1 if l==3 else 1)
                        for i in poss[p[0]]:
                            if not all(i+j in poss[q] for j,q in enumerate(p)):continue
                            focus=runs[i:i+l]
                            chain=sum(focus,[])
                            for scope in (['all','other'] if scan not in (194,195) else ['all']):
                                k=(scope,code(p))
                                stats[k]['count']+=1
                                stats[k]['atleast3']+=len(core)>=3
                                stats[k]['atleast5']+=len(core)>=5
                            observed.append(dict(method=method,scan=scan,row=line[0].line,kind=line[0].kind,order=code(p),core=' '.join(core),**{'length':len(core)},first=chain[0].ink,last=chain[-1].ink,ink=c.addr(chain),box=c.boxes(chain),firm=int(all(firm(w) for w in focus)),recorded=' | '.join(' '.join(c.seq(w)) for w in focus)))
                            if l==2 and i+2<n:
                                third=tuple(set(range(3))-set(p))[0]
                                following=runs[i+2]
                                if not all(m.certain for m in following):continue
                                if method=='firm' and not firm(following):continue
                                success.append(dict(method=method,scan=scan,row=line[0].line,order=code(p),start=chain[0].ink,end=chain[-1].ink,core=' '.join(core),length=len(core),prediction=' '.join(pref[third]+core),following=c.addr(following),actual=' '.join(c.seq(following)),correct=int(i+2 in poss[third]),copy_first=int(i+2 in poss[p[0]]),copy_second=int(i+2 in poss[p[1]])))
    for scope in ('all','other'):
        for l in (2,3):
            for p in permutations(range(3),l):
                k=scope,code(p)
                rows.append(dict(method=method,scope=scope,order=code(p),row_core_sets=exp[k]['rows'],count=stats[k]['count'],shuffle=round(exp[k]['shuffle'],3),atleast3=stats[k]['atleast3'],shuffle3=round(exp[k]['shuffle3'],3),atleast5=stats[k]['atleast5']))
save('summary',rows)
save('sites',observed)
save('predict',success)
x=('G3','G296','G296','G64','G75')
y=('G2','G296','G4','G75')
suffixes=[]
echo=[]
def group(w):return ' '.join(c.seq(w)) if w else ''
for scan,ll in book.items():
    for line in ll:
        ww=list(c.units([line]))
        for i,w in enumerate(ww):
            if form(w,True,False)==y:
                prev=ww[max(i-3,0):i]
                suffixes.append(dict(scan=scan,row=line[0].line,ink=c.addr(w),box=c.boxes(w),firm=int(firm(w)),prior=' | '.join(map(group,prev)),preceding_ink=c.addr(sum(prev,[]))))
            if form(w,True,False) in {x,pref[1]+x,pref[2]+x,x[:-1]+long}:
                after=ww[i+1] if i+1<len(ww) else []
                echo.append(dict(scan=scan,row=line[0].line,ink=c.addr(w),box=c.boxes(w),firm=int(firm(w)),recorded=group(w),following=group(after),following_ink=c.addr(after)))
save('following',suffixes)
save('core',echo)
# Selection is by current group identifiers. Images not opened for this test.
src=[r for r in c.rows(A/'dictionary/10-review/corpus/sources.csv') if int(r['order']) in (44,68,137,144,156,185,193,194,195,197)]
save('sources',[dict(r,file='../../../../'+r['file']) for r in src])

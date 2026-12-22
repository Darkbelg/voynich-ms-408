from parallel import *
from itertools import combinations
def alternation(ll):
    tab=[]
    for s,mode in product([139,150],['index','trial']):
        U=list(units(ll[s],mode))
        z=[code(u) if ok(u) else () for u in U]
        pf=('G1',)
        ix=[i for i,g in enumerate(z) if g in (pf+M,pf+N)]
        obs=tuple(i for i,j in enumerate(ix) if z[j]==pf+N)
        def near(r):
            return [j for j in range(max(0,r-5),min(r+6,len(z))) if len(z[j])>=4 and z[j] not in (pf+M,pf+N,M,N)]
        def repeats(lo):
            return any(a<b and z[a]==z[b] for a,b in product(near(ix[lo]),near(ix[lo+2])))
        for n in (5,7):
            eligible=[i for i in range(len(ix)-n+1) if ix[i+n-1]-ix[i]<130]
            good={i:repeats(i) for i in eligible}
            for limit in ('all','shared' if n==5 else 'known adjacent'):
                counts=Counter()
                for w in combinations(range(len(ix)),len(obs)):
                    if limit=='known adjacent' and any((j in w or j+1 not in w) for j in range(len(ix)-1) if ix[j+1]==ix[j]+1 and j not in obs and j+1 in obs):continue
                    v=sum((limit!='shared' or good[i]) and all((j in w)!=(j+1 in w) for j in range(i,i+n-1)) for i in eligible)
                    counts[v]+=1
                    if w==obs:actual=v
                total=sum(counts.values())
                tab.append(dict(scan=s,mode=mode,n=n,condition=limit,cups=len(ix)-len(obs),rings=len(obs),actual=actual,
                    any=sum(v for k,v in counts.items() if k),tail=sum(v for k,v in counts.items() if k>=actual),total=total))
    put('reorder',tab)
def tests(pp,cp):
    hits=[]
    special={135,136,153,154,139,140,149,150}
    sides={s:('earlier' if s in special else 'pool' if s in [141,142,147,148] else 'side' if s in [143,144,145,146] else 'f76+83' if s in S else 'elsewhere') for s in pp}
    ids={m.word for vv in cp.values() for g in vv for m in g}
    for mode in ('index','trial'):
        for s,ll in pp.items():
            for l in ll:
                U=list(units([l],mode))
                z=[code(u) if ok(u) else () for u in U]
                for i,x in enumerate(z):
                    form=x[1:] if x[:1]==('G1',) else x
                    pf=int(form!=x)
                    if form not in [M,O,C[1:]]:continue
                    kind={M:'single',O:'double',C[1:]:'bridge'}[form]
                    for gap in (0,1,2):
                        k=i+1+gap
                        if k>=len(z) or not all(z[i:k+1]):continue
                        y=z[k]
                        target=y[1:] if y[:1]==('G1',) else y
                        if target not in (N,N+('G75',)):continue
                        joint=str(pf)+str(int(target!=y))
                        t=sides[s] if eligible(l,ids) else 'other'
                        hits.append(dict(mode=mode,site=t,variant=kind,prefix=joint,end='tail' if target!=N else 'cross',gap=gap,**loc(sum(U[i:k+1],[]))))
    put('double-ink',hits)
if __name__=='__main__':
    pp=pages()
    cp=caption_list(pp)
    alternation(prepare(pp,cp))
    tests(pp,cp)

from scene import *
from random import Random
from math import comb
from itertools import permutations
import re
M=('G87','G3','G296','G64','G75')
N=('G87','G3','G87','G54')
O=B[1:]
P=('G87','G3','G296','G64','G57','G54')
heads={'pair':(M,N),'arches':(O,P),'figure':(A[1:],O)}
def prepare(pp,cap):
    ids={m.word for vv in cap.values() for g in vv for m in g}
    return {s:[l for l in ll if eligible(l,ids)] for s,ll in pp.items()}
def compare(pp,cap):
    indexed=prepare(pp,cap)
    labels={s:{code(u) for u in cap[s] if ok(u) and len(u)>=3 and u[0].base=='G87'} for s in sorted(S)}
    lc=defaultdict(set)
    for s,w in labels.items():
        for pair in permutations(w,2):lc[pair].add(s)
    shared={p:g for p,g in sorted(lc.items()) if len(g)>=2}
    hits=[];trials=[]
    for prefix in [True,False]:
        for first in [0,4]:
            txt=[defaultdict(set),defaultdict(set)]
            for s in sorted(S):
                for l in indexed[s][:(first or None)]:
                    U=list(units([l]))
                    z=[code(u) if ok(u) else () for u in U]
                    for i,x in enumerate(z):
                        for gap in [0,1]:
                            k=i+1+gap
                            if k>=len(z) or (gap and not z[i+1]):continue
                            if prefix and not (x[:1]==('G1',) and z[k][:1]==('G1',)):continue
                            p=x[int(prefix):],z[k][int(prefix):]
                            if p not in shared:continue
                            txt[1][p].add(s)
                            if not gap:txt[0][p].add(s)
            for gap,db in enumerate(txt):
                pairs=[];meta=dict(prefix=int(prefix),first=first,gap_up_to=gap)
                for p,ls in shared.items():
                    ts=db[p];n=len(ls&ts)
                    if len(ts)<2:continue
                    r,k=len(ts),len(ls)
                    prob=sum(comb(r,j)*comb(20-r,k-j) for j in range(2,min(k,r)+1) if k-j<=20-r)/comb(20,k)
                    rec=lambda v:' '.join(map(str,sorted(v)))
                    hits.append(dict(**meta,left=string(p[0]),right=string(p[1]),labels=rec(ls),prose=rec(ts),same=rec(ls&ts),pages=n,two_or_more=prob))
                    pairs.append((tuple(s-135 for s in sorted(ls)),ts))
                obs=sum(len({s+135 for s in h}&t)>=2 for h,t in pairs)
                rng=Random(139150)
                n=49999;staff=sorted(S);tail=anytwo=total=0
                for _ in range(n):
                    rng.shuffle(staff)
                    w=sum(sum(staff[s] in b for s in a)>=2 for a,b in pairs)
                    tail+=w>=obs;anytwo+=w>0;total+=w
                trials.append(dict(**meta,eligible=len(pairs),any_pair_repeats=obs,draws=n,expected=total/n,any_two=anytwo,tail=tail,p=(1+tail)/(1+n)))
    put('comparisons',hits);put('matched',trials)
def find(pp,cap):
    pool=prepare(pp,cap)
    found=[];spread=[];sup=[]
    endings={('G2','G64','G75'):'bar',('G2','G296','G64','G75'):'bar+1',('G296','G2','G64','G75'):'1+bar',M[2:]:'one',O[2:]:'two',('G296',)+O[2:]:'three'}
    pre=('G1',)
    for s,ll in pool.items():
        for n,l in enumerate(ll):
            for mode in ('index','trial'):
                U=list(units([l],mode))
                z=[code(u) if ok(u) else () for u in U]
                for i,x in enumerate(z):
                    for tag,(a,b) in heads.items():
                        for direction,(a1,b1) in [('forward',(a,b)),('reverse',(b,a))]:
                            if x not in (a1,pre+a1):continue
                            for k in range(i+1,min(i+4,len(z))):
                                if z[k] not in (b1,pre+b1):continue
                                y=z[k+1] if k+1<len(z) else ()
                                found.append(dict(mode=mode,tag=tag,direction=direction,first=n+1,gap=k-i-1,prefix=str(int(x!=a1))+str(int(z[k]!=b1)),next=string(y),after=addr(U[k+1]) if y else '',cups=endings.get(y,''),**loc(sum(U[i:k+1],[]))))
            for tag,(a,b) in heads.items():
                for direction,(a1,b1) in [('forward',(a,b)),('reverse',(b,a))]:
                    q=pre+a1+pre+b1
                    z=code(l)
                    for i in range(len(l)-len(q)+1):
                        if z[i:i+len(q)]!=q:continue
                        g=l[i:i+len(q)]
                        k=i+len(q)
                        f=z[k:k+6]
                        spread.append(dict(tag=tag,direction=direction,first=n+1,next=string(f),cups=' '.join(d for e,d in endings.items() if f[:len(e)]==e),**loc(g)))
    put('next',found);put('unbroken',spread)
def cups(pp,cp):
    # Open cup series and a connected pair. Alternative endings are kept as observed.
    ids={m.word for vv in cp.values() for g in vv for m in g}
    trials=[];totals=[];counts=Counter()
    for s,ll in pp.items():
        for l in ll:
            for u in units([l]):
                z=code(u)
                pf=z[:1]==('G1',)
                if z[int(pf):int(pf)+2]!=M[:2]:continue
                q=z[int(pf)+2:];bar=q[:1]==('G2',)
                count=0
                while count<len(q) and q[count]=='G296':count+=1
                if not bar and not count:continue
                rest=q[1 if bar else count:]
                role='figure' if u[0].word in ids else l[0].kind
                clean=ok(u)
                label='bridge' if bar else str(count)
                match=rest==('G64','G75')
                triple=any(r['note']=='triple' and int(r['scan'])==s and int(r['head'])-65<=height(u)<=int(r['end'])+65 for r in bands)
                if clean and match:
                    counts[s,role,int(pf),label,int(triple)]+=1
                trials.append(dict(role=role,prefix=int(pf),cups=label,ending=string(rest),same=int(match),triple_zone=int(triple),**loc(u)))
    put('series',trials)
    put('counts',[dict(scan=s,role=r,prefix=p,cups=n,triple_zone=t,occurrences=v) for (s,r,p,n,t),v in sorted(counts.items())])
if __name__=='__main__':
    pp=pages()
    cp=caption_list(pp)
    compare(pp,cp)
    find(pp,cp)
    cups(pp,cp)

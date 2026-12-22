from test import *
from functools import lru_cache

@lru_cache(maxsize=60000)
def size(leaf,w,h):
    c=Counter()
    for d in range(500):
        for i in range(-d,d+1):
            j=d-abs(i)
            for k in ([j,-j] if j else [0]):
                c.update(x.val for x in boxes.get((w+i,h+k),[]) if x.leaf!=leaf)
        if c.total()>=51:return min(c,key=lambda g:(-c[g],g))
    raise Exception((w,h))

def pure(k):return tuple(tuple(x[0] for x in side) for side in k)
def px(a,k):
    u,i=a.segdata
    return tuple(tuple((g,u[j+1].box[0]-u[j].box[2]>=15)
        for (g,_),j in zip(side,range(i-1,-1,-1) if p==0 else range(i,len(u)-1)))
        for p,side in enumerate(k))
def mode(p):
    z=Counter(b.val for b in p)
    return z.most_common(1)[0][0] if z else ''
def counts(p):return ids(f'{g}:{n}' for g,n in Counter(b.val for b in p).most_common())
def show(a):return dict(scan=a.s,folio=src[a.s]['folio'],row=a.r,ink=a.ink,box=ids(a.box),form=a.val)
def loc(a,l,r):
    u,i=a.segdata
    seg=u[i-l:i+r+1]
    return dict(**show(a),window=ids(x.ink for x in seg),gaps=ids(y.box[0]-x.box[2] for x,y in zip(seg,seg[1:])),
        cuts=ids(int(x.cut) for x in seg[:-1]),tier=tier(a),local=src[a.s]['local'],yale=src[a.s]['yale'])
select=[int(t['ink']) for i,t in enumerate(table(OUT/'holes.tsv'),1) if i<=9 or i==13]
print(select,flush=True)
assert select==[142023003,78015010,124001053,84004006,32011010,142027003,166001005,143033036,124006009,73007003]
cases=[];special=[];complete=[];labelsout=[];hits=[]
for a in examples:
    if not a.val and a.ink not in select:continue
    L,R=a.ctx
    if a.val and len(R)>=3 and not L[0][1] and [x[1] for x in R]==[True,False,False]:
        k=L[:1],R
        v=votes(a,k)
        if v:
            g,n,t,c,p=v
            short=votes(a,(L[:1],R[:2]))[0]
            special.append(dict(**show(a),tier=tier(a),left=L[0][0],r1=R[0][0],r2=R[1][0],r3=R[2][0],long=g,short=short,n=n,total=t))
    u=rank(a)
    if not u:continue
    l,r=u['left'],u['right']
    k=L[:l],R[:r]
    uncut=[b for b in raw[pure(k)] if a.leaf!=b.leaf]
    far=int((l==3 and L[0][1]) or (r==3 and R[0][1]))
    columns=dict(**show(a),left=l,right=r,across=far,tier=tier(a),n=u['n'],total=u['total'],long=u['guess'],short=u['short'],two=u['two'],near=u['near'],size=size(a.leaf,*dim(a)),uncut=mode(uncut),label=u['label'])
    if a.val:
        complete.append(columns)
        continue
    pool=votes(a,k)[4]
    pt=[b for b in uncut if px(b,k)==px(a,k)]
    cases.append(dict(**columns,ref=u['ref'],votes=counts(pool),leaves=len({b.leaf for b in pool}),two_votes=counts(votes(a,(k[0][:2],k[1][:2]))[4]),uncut_votes=counts(uncut),same_px=int(px(a,k)==k),px_votes=counts(pt)))
    for b in [a]+pool:hits.append(dict(target=a.ink,**loc(b,l,r)))
    for b in labels.get(a.w[0]+(u['guess'],)+a.w[1],[]):
        if b.leaf!=a.leaf:labelsout.append(dict(target=a.ink,**show(b),word=ids(a.w[0]+(u['guess'],)+a.w[1])))
write(OUT/'controls.tsv',complete)
write(OUT/'specific.tsv',special)
write(OUT/'targets.tsv',cases)
write(OUT/'copies.tsv',hits)
write(OUT/'labels.tsv',labelsout)
write(OUT/'sources.tsv',[src[s] for s in sorted(src)])

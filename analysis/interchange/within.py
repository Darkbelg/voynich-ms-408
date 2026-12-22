"""Among exact or nearly matched predecessors of X and Y, how often does G1 follow?"""
from follow import T, pairs, show, save, marks, Counter, defaultdict
from math import comb
from fractions import Fraction

def triples(mode):
    # pairs with matching shared run ID in one scan, row and segment
    last=None
    for f,n,row,end,x,y,a,d in pairs(mode):
        if last:
            pn,pr,pred,target,pa,pd=last
            if (n,row,x)==(pn,pr,target) and show(x) in T and a<=pd and a>pa:
                yield dict(scan=n,row=row,prev=show(pred),target=show(x),after=show(y),start=marks[pa][0][2],stop=marks[d][-1][2])
        last=n,row,x,y,a,d

def counts(data,mode,key):
    groups=defaultdict(Counter)
    for d in data:
        k=tuple(d[col] for col in key)
        groups[k][d['target'],d['after'][0]=='◇']+=1
    null={0:Fraction(1)}
    tot=Counter()
    for c in groups.values():
        u,v,w,z=(c[t,b] for t in T for b in (True,False))
        x,y,m=u+v,w+z,u+w
        if not x or not y:continue
        tot.update(dict(groups=1,X=x,Y=y,X_G1=u,Y_G1=w,higher=int(u*y>w*x),lower=int(u*y<w*x),tie=int(u*y==w*x)))
        nxt=defaultdict(Fraction)
        for i in range(max(0,m-y),min(m,x)+1):
            p=Fraction(comb(x,i)*comb(y,m-i),comb(x+y,m))
            for j,q in null.items():nxt[j+i]+=p*q
        null=nxt
    assert sum(null.values())==1
    return dict(mode=mode,match='+'.join(key),**tot,mean_X_G1=round(float(sum(j*q for j,q in null.items())),3),
                tail=format(float(sum(q for j,q in null.items() if j>=tot['X_G1'])),'.6g'))
out=[]
for mode in ('book','strict','clear','join'):
    ds=list(triples(mode))
    if mode=='book':save('within-sites.tsv',ds)
    for key in (('prev',),('scan',),('scan','prev')):
        result=counts(ds,mode,key)
        if result.get('groups'):out.append(result)
save('within.tsv',out)

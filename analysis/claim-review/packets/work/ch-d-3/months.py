from itertools import combinations
C='ROROORRORORO'
civ=[31,None,31,30,31,30,31,31,30,31,30,31]
def best(col,t):
    n=sum(v is not None for v in t);b=99
    for d in(1,-1):
        for s in range(12):
            for hi in 'RO':
                m=sum(1 for i,v in enumerate(t) if v is not None and ((col[(s+d*i)%12]==hi)!=(v==31)))
                b=min(b,m)
    return b,n
print('civil',best(C,civ))
civ28=civ[:];civ28[1]=30
print('civil, Feb as short',best(C,civ28))
alt=[31,30]*6
print('strict alternation',best(C,alt)); a2=alt[:];a2[1]=None; print('alternation Feb free',best(C,a2))
k=0;N=0;from collections import Counter;h=Counter()
for c in combinations(range(12),6):
    s=''.join('R' if i in c else 'O' for i in range(12)); h[best(s,civ)[0]]+=1
print(h)
# strict alternation with February free: how common is a fit this good?
h2=Counter(); hl=Counter()
for c in combinations(range(12),6):
    s=''.join('R' if i in c else 'O' for i in range(12)); h2[best(s,a2)[0]]+=1; hl[best(s,alt)[0]]+=1
print('alternation Feb free, all 6/6 orders',sorted(h2.items())); print('strict 12',sorted(hl.items()))
# longest run of one colour, and best split in halves
print('best half split', max(sum((C+C)[s+i]=='R' for i in range(6)) for s in range(12)))

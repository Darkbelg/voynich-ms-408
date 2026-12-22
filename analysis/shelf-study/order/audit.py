"""Post-release checks. Keep these exploratory."""
from order import *
from fractions import Fraction
rr=load(True)
bs=[b for b in bands(rr) if b[0].s in HOLD]
dest=list(destinations(rr))
find_hits(bs,dest)
def shuffle(length=False,direction=False):
    totals={0:Fraction(1)}
    for i,b in enumerate(bs,1):
        ids=[j for j,r in enumerate(b) if eligible(r,False)]
        wins=[(j,j+1) for j in ids if j+1 in ids]
        if not wins:continue
        support={(j,k) for j,k in itertools.permutations(ids,2)
             if b[j].q!=b[k].q and any(witness([b[j],b[k]],'base',target) for target in ('herbal','stars','near'))}
        if not support:continue
        values=Counter()
        for perm in itertools.permutations(ids):
            if length and any(len(b[j].m)!=len(b[k].m) for j,k in zip(perm,ids)):continue
            if direction and perm not in [tuple(ids),tuple(reversed(ids))]:continue
            lookup=dict(zip(ids,perm))
            values[sum((lookup[j],lookup[k]) in support for j,k in wins)]+=1
        print(i,values,sorted(support))
        new=Counter()
        for val,mass in totals.items():
            for n,count in values.items():new[val+n]+=mass*Fraction(count,sum(values.values()))
        totals=new
    print('exact',totals,'p',sum(mass for val,mass in totals.items() if val>=4))
shuffle()
shuffle(length=True)
shuffle(direction=True)
labels=[]
for i in [2,4,17]:
    for r in bs[i-1]:
        if not eligible(r,False):continue
        labels.append(dict(band=i,location=address(r,0,len(r.m)),
            **{f'{d}_{mode}':len(r.hits[mode,d]) for d in ['ingredient','herbal','stars'] for mode in ['base','group','trial']}))
        print(r.id,r.strict)
table(OUT/'frequency.tsv',labels)
lookup={r.id:r for r in rr}
for hit in read(OUT/'new-hits.tsv'):
    if hit['method'] not in ['base','group'] or hit['target'].startswith('one_'):continue
    for desc in hit['destinations'].split():
        key,t=desc.split('@')
        j,n=map(int,t.split('#')[0].split('+'))
        k=j+n
        r=lookup[key]
        print(desc,r.strict[j:k],(j,k) in r.groups,(j,k) in r.trial,'gaps',[(r.m[a+1][5][0]-r.m[a][5][2]) if 0<=a<len(r.m)-1 else '-' for a in range(j-1,k)])
reverse=[]
for i,b in enumerate(bs,1):
    for a,c in zip(b,b[1:]):
        if not (eligible(a,False) and eligible(c,False)) or a.q==c.q:continue
        for mode in ('base','group','trial'):
            for target in ('herbal','near','stars'):
                path=witness([c,a],mode,target)
                if path:
                    reverse.append(dict(method=mode,n=2,target=target,band=i,
                            labels=' '.join(address(r,0,len(r.m)) for r in (c,a)),
                            destinations=' '.join(address(*x) for x in path)))
table(OUT/'reverse.tsv',reverse)

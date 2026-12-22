"""Permutation test with fixed outer groups, incomplete slots and segment vocabularies."""
from measure import *
def simulations(rows,policy,nrep=999):
    rng=random.Random(408)
    segments=[]
    for ls in rows.values():
        if len(ls)<4:continue
        v=[r.g for r in ls]
        keys=[j for j in range(1,len(ls)-1) if v[j]]
        wins=[j for j in range(3,len(ls)) if all(v[j-3:j+1])]
        # Equality cannot occur if all labels are unique.
        if wins and len(set(filter(bool,v)))<sum(map(bool,v)):
            segments.append((v,keys,wins))
    draws=[]
    for j in range(nrep+1):
        m1=m2=m3=aba=abab=aaaa=0
        for seq,keys,wins in segments:
            v=seq.copy()
            if j:
                vals=[seq[i] for i in keys]
                rng.shuffle(vals)
                for i,x in zip(keys,vals):v[i]=x
            for i in wins:
                a,b,c,d=v[i-3:i+1]
                m1+=c==d
                m2+=b==d
                m3+=a==d
                aba+=a==c!=b
                abab+=a==c!=b==d
                aaaa+=a==b==c==d
        draws.append(dict(back1=m1,back2=m2,back3=m3,mid_minus_neighbours=m2-(m1+m3)/2,
                          ABA=aba,ABAB=abab,AAAA=aaaa))
    for k in draws[0]:
        obs=draws[0][k];x=sorted(d[k] for d in draws[1:])
        yield dict(policy=policy,measure=k,observed=obs,expected=round(mean(x),3),low=x[24],high=x[-25],
                   ge=sum(a>=obs for a in x),draws=nrep)
if __name__=='__main__':
    source=data()
    save('shuffle',(r for p in ['book','join','clear'] for r in simulations(segments(source,p),p)))

"""One more descent? Conditional comparison of position with fixed base and scan counts."""
from corpus import *
from math import comb
from random import Random
def main():
    pp=pages()
    focus=('G87','G3','G57','G63')
    other=('G2','G87','G3')
    rng=Random(75063)
    results=[]; bases=[]; cases=[]
    for mode in ('index','trial'):
        known=defaultdict(list)
        for scan,ll in pp.items():
            for line in ll:
                if not line or line[0].kind!='line': continue
                groups=list(units([line],mode))
                if len(groups)<2:continue
                for j,u in enumerate(groups):
                    if len(u)<2 or not all(m.certain for m in u):continue
                    p='row' if j==len(groups)-1 else 'break' if u[-1].seg!=groups[j+1][0].seg else 'inside'
                    known[seq(u)].append((u,p))
                    if seq(u,False) in (focus,other,focus+('G75',),other+('G75',)):
                        cases.append(dict(mode=mode,scan=scan,ink=addr(u),box=boxes(u),position=p,codes=' '.join(seq(u))))
        for name in ('F073','poppy','other G63','G54','all except G63'):
            if name in ('F073','poppy'):
                q=focus if name=='F073' else other
                sample={q:[[z for t,ww in known.items() for z in ww if seq(z[0],False)==q+s] for s in ((),('G75',))]}
            else:
                sample={q:(u,known[q+('G75',)]) for q,u in known.items() if len(u)>=2 and len(known.get(q+('G75',),[]))>=2 and
                  seq(u[0][0],False) not in (focus,other) and (q[-1]=='G63' if name=='other G63' else
                   q[-1]=='G54' if name=='G54' else q[-1]!='G63')}
            total=Counter()
            fixed=variable=expected=0
            draws=Counter()
            for q,vv in sample.items():
                ss=defaultdict(Counter)
                c=Counter()
                for b,ww in enumerate(vv):
                    for mm,p in ww:
                        ss[mm[0].scan][b,int(p=='row')]+=1
                        c[('long' if b else 'short')+'_'+p]+=1
                bases.append(dict(mode=mode,group=name,base=' '.join(q),**{side+'_'+p:c[side+'_'+p] for side in ['short','long'] for p in ['row','break','inside']}))
                total.update(c)
                for counts in ss.values():
                    n=sum(counts.values());a=counts[1,1]+counts[1,0];b=counts[1,1]+counts[0,1]
                    if not (a*b and a<n and b<n):
                        fixed+=counts[1,1]
                        continue
                    variable+=counts[1,1];expected+=a*b/n
                    draws[n,a,b]+=1
            # The exact upper tail is a convolution of within-scan, within-base draws.
            dist=Counter({0:1.})
            for (n,a,b),reps in draws.items():
                for _ in range(reps):
                    prev=dist
                    dist=Counter()
                    for i in range(max(0,a+b-n),min(a,b)+1):
                        prob=comb(a,i)*comb(n-a,b-i)/comb(n,b)
                        for j,p in prev.items():dist[i+j]+=p*prob
            tail=min(1.,sum(p for i,p in dist.items() if i>=variable))
            results.append(dict(mode=mode,group=name,bases=len(sample),**{side+'_'+p:total[side+'_'+p]
                for side in ['short','long'] for p in ['row','break','inside']},fixed=fixed,variable=variable,
                expected=round(expected,3),strata=sum(draws.values()),p=tail,adjusted=min(1.,tail*10)))
    save('edge-tests.tsv',results)
    save('edge-bases.tsv',bases)
    save('edge-examples.tsv',cases)
if __name__=='__main__':main()

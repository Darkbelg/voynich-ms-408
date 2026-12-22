"""Repeat the experiment with interior groups downsampled to the turn counts."""
from collections import Counter, defaultdict
from dataclasses import replace
from math import log2
from random import Random
from statistics import mean
from .data import edition, rows, cases, OUT, STAR, write
from .test import forecast

def main():
    ps=edition()
    rr=rows(ps)
    out=[]
    for rule in ('book','px'):
        data=[x for x in cases(ps,rr,rule) if min(len(x.a),len(x.b))>=2]
        n=Counter((x.s,x.role) for x in data)
        for rep in range(6):
            rng=Random(185016051+rep)
            test=[]
            for s in sorted(STAR):
                v=[x for x in data if x.role=='inside' and x.s==s]
                rng.shuffle(v)
                for role in ('ordinary','star'):
                    test.extend(replace(v.pop(),role='pseudo-'+role) for _ in range(n[s,role]))
                test.extend(v)
            forecast(test,control=True)
            for role in ('ordinary','star'):
                for a in (.1,.5,1.):
                    z=defaultdict(list)
                    for x in test:
                        if x.role=='pseudo-'+role:z[x.s].append(log2(1-a+a*2**x.extra))
                    out.append(dict(rule=rule,rep=rep,n_as=role,n=sum(map(len,z.values())),weight=a,bits=mean(map(mean,z.values()))))
            write(OUT/'scarcity.tsv',out)

if __name__=='__main__':main()

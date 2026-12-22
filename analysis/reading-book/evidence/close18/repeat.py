from .extract import *
from ..switch14.predict import leaf
from random import Random
from statistics import mean

def main():
    out=[]; matches=[]
    for mode in ('book','px'):
        data=list(table(O/(mode+'.tsv')))
        for role in ('end','wrap','simend','simwrap'):
            z=[t for t in data if t['kind']==role]
            for equal in (True,False):
                rng=Random(1701)
                strata=defaultdict(list)
                for i,t in enumerate(z):
                    strata[t['scan'],len(t['B'].split()) if equal else 0].append(i)
                blocks=[q for q in strata.values() if len({z[i]['B'] for i in q})>1]
                prior=defaultdict(list);pairs=[];look={}
                for i,t in enumerate(z):
                    a,b=t['A'],t['B']
                    for j in prior[a]:
                        u=z[j]
                        if leaf(int(u['scan']))==leaf(int(t['scan'])):continue
                        if equal and len(b.split())!=len(u['B'].split()):continue
                        pairs.append((i,j))
                        if equal and b==u['B']:
                            matches.append(dict(mode=mode,role=role,first=u['first'],last=u['last'],second=t['first'],other=t['last'],A=a,B=b))
                    prior[a].append(i)
                values=[t['B'] for t in z]
                def count():
                    return sum(values[i]==values[j] for i,j in pairs)
                actual=count()
                results=[]
                for _ in range(1000):
                    for block in blocks:
                        a=[values[k] for k in block]
                        rng.shuffle(a)
                        for i,j in zip(block,a):values[i]=j
                    results.append(count())
                results.sort()
                out.append(dict(mode=mode,role=role,fixLength=int(equal),total=len(z),mobile=sum(map(len,blocks)),repeat=actual,expected=mean(results),
                    low=results[24],high=results[974],greaterEqual=sum(k>=actual for k in results)))
    write(O/'repeat.tsv',out);write(O/'matches.tsv',matches)
if __name__=='__main__':main()

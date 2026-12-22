from .extract import *
from ..switch14.predict import leaf
from random import Random
from statistics import mean

def main():
    out=[]
    for mode in ('book','px'):
        data=list(table(O/(mode+'.tsv')))
        for role in ('simwrap','inside','wrap','end','simend'):
            rows=[t for t in data if t['kind']==role] if role!='inside' else list({(t['scan'],t['row']):t for t in data if t['kind']=='inner' and t['edge']!='stop'}.values())
            for idx in (0,-1):
                items=defaultdict(set)
                def key(t):
                    b=t['B'].split()
                    return t['scan'],len(b),b[idx]
                for t in rows:items[key(t)].add(t['B'])
                z=[t for t in rows if len(items[key(t)])>1]
                prior=defaultdict(list);pairs=[]
                for i,t in enumerate(z):
                    a,b=t['A'],t['B']
                    for j in prior[a,len(b.split())]:
                        if leaf(int(z[j]['scan']))!=leaf(int(t['scan'])):pairs.append((i,j,a))
                    prior[a,len(b.split())].append(i)
                for limit in (2,3):
                    rng=Random(1701)
                    strata=defaultdict(list)
                    for i,t in enumerate(z):strata[key(t)[:limit]].append(i)
                    blocks=list(strata.values())
                    values=[t['B'] for t in z]
                    def count():
                        return sum(values[i]==values[j] and a!=values[i] for i,j,a in pairs)
                    actual=count();results=[]
                    for _ in range(500):
                        for block in blocks:
                            a=[values[k] for k in block]
                            rng.shuffle(a)
                            for i,j in zip(block,a):values[i]=j
                        results.append(count())
                    v=sorted(results)
                    out.append(dict(mode=mode,role=role,site='first' if idx==0 else 'last',fixed=int(limit==3),total=len(z),groups=len(blocks),repeat=actual,expected=mean(v),
                        low=v[12],high=v[487],greaterEqual=sum(k>=actual for k in v)))
    write(O/'initial.tsv',out)
if __name__=='__main__':main()

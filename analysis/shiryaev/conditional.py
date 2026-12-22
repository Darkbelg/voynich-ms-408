"""What still matches if the immediately preceding run and scan stay fixed?"""
from measure import *
def conditioned(rows,policy,exclude_row=False):
    # Conditional benchmark. Each eligible position borrows an earlier-source slot from another row if requested,
    # always with exactly the same scan, final/interior class and middle group.
    for middle in ('whole','opening'):
        buckets=defaultdict(list)
        for n,row,s,i,win in four(rows):
            a,b,c,d=(r.g for r in win)
            buckets[n,i+4==len(rows[n,row,s]),c if middle=='whole' else c[:2]].append((row,b,d))
        for mode in ('whole','opening','different'):
            group=defaultdict(Counter)
            for (n,end,c),pairs in buckets.items():
                if len(pairs)<2 or (exclude_row and len({p[0] for p in pairs})<2):continue
                if mode=='whole':vals=pairs
                else:vals=[(r,x[:2],y[:2]) for r,x,y in pairs]
                def same(xs):
                    donors=Counter(x for r,x,y in xs)
                    if not exclude_row:
                        return sum(x==y for r,x,y in xs),sum(donors[y] for r,x,y in xs)/len(xs)
                    same_row=Counter((r,x) for r,x,y in xs)
                    here=Counter(r for r,x,y in xs)
                    return sum(x==y for r,x,y in xs),sum((donors[y]-same_row[r,y])/(len(xs)-here[r]) for r,x,y in xs)
                obs,expected=same(vals)
                if mode=='different':
                    a,b=same(pairs)
                    obs-=a;expected-=b
                for sample in ['all',region(n),str(leaf(n))]:
                    group[sample].update(dict(targets=len(pairs),observed=obs,expected=expected))
            r=random.Random(408)
            perleaf=[(v['observed']-v['expected'],v['targets']) for k,v in group.items() if k.isdigit()]
            difs=[]
            for _ in range(2000):
                a,b=zip(*r.choices(perleaf,k=len(perleaf)))
                difs.append(100*sum(a)/sum(b))
            difs.sort()
            for k,v in group.items():
                if k.isdigit():continue
                yield dict(policy=policy,middle=middle,metric=mode,sample=k,targets=v['targets'],hits=v['observed'],
                           expected=round(v['expected'],2),difference_pp=round(100*(v['observed']-v['expected'])/v['targets'],3),
                           low=round(difs[49],3) if k=='all' else '',high=round(difs[1949],3) if k=='all' else '')
if __name__=='__main__':
    source=data()
    save('conditional',(r for p in ['book','join','clear'] for r in conditioned(segments(source,p),p)))


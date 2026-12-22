"""Descriptive simulation under fixed ring vocabulary. No claim of independent prediction."""
from overlap import *
def run(pool,n,seed):
    rng=random.Random(seed)
    q=defaultdict(list)
    for (x,y),ws in other.items():
        key=tuple(sorted([x,y]))
        if len(x+y)>=11:q[key].extend((index[a]['p'],x,y)for a,b in ws)
    # Map each ordered pair to destination panels. Preserve distinct pairs even if repeated.
    hits={}
    for key,rows in q.items():
        for x,y in set([key,key[::-1]]):
            hits[x,y]=[(p,key,any(a==x and b==y and pp==p for pp,a,b in rows))for p in {t[0]for t in rows}]
    groups=defaultdict(list);k={w:index[w]['k']for w in inband}
    for w in k:
        if index[w]['use']:
            attr=() if pool=='band' else (len(k[w]),) if pool=='length' else (len(k[w]),k[w][0])
            groups[inband[w],*attr].append(w)
    mutable=[(ws,[k[w] for w in ws])for ws in groups.values() if len(ws)>1]
    poolpairs=[(w,v,index[w]['p'])for w,v in zodiac if pool=='band' or len(k[w]+k[v])>=11]
    total_target=3 if before else 2
    def trial():
        tallies=defaultdict(set);direct=defaultdict(set)
        for w,v,p in poolpairs:
            for dest,key,same in hits.get((k[w],k[v]),()):
                tallies[p,dest].add(key)
                if same:direct[p,dest].add(key)
        return (max(map(len,tallies.values()),default=0),max(map(len,direct.values()),default=0),int(any(len(tallies[k])>=total_target and len(direct[k])>=2 for k in list(direct))),len(tallies['f72r1','f112r']))
    real=trial()
    assert real==(total_target,2,1,total_target)
    counters=[Counter() for v in real]
    for _ in range(n):
        for ws,values in mutable:
            rng.shuffle(values)
            for w,x in zip(ws,values):k[w]=x
        for counts,v in zip(counters,trial()):counts[v]+=1
    for name,value,counts in zip(['maximum','maximum_same_order','both_at_one_location','selected_taurus_112r'],real,counters):
        yield dict(pool=pool,measure=name,trials=n,seed=seed,observed=value,at_least=sum(f for v,f in counts.items() if v>=value),counts=json.dumps(counts,sort_keys=True))
if __name__=='__main__':
    rows=[]
    for i,rule in enumerate(['band','length','initial']):
        rows.extend(run(rule,10000,40831+i))
        print(rule,[r['at_least'] for r in rows[-4:]],flush=True)
    save('return/before-shuffle.tsv' if before else 'return/shuffle.tsv',rows)

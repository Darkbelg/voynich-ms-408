"""Exploratory coverage at 95%, repeated with shuffled outcomes by manuscript block."""
from random import Random
from positions import HERE, rows, Counter, defaultdict

data = list(rows(HERE/'row-test.tsv'))
fields = ('last','secondlast','following','after','break_type','prev_pair','flanks')
for d in data:
    d['prev_pair']=(d['secondlast'],d['last'])
    d['flanks']=(d['last'],d['after'])
blocks = defaultdict(list)
for i,r in enumerate(data):
    blocks[next(end for end in (42,82,120,158,182,206) if int(r['scan'])<=end),bool(r['previous'])].append(i)

# Exclude the target's entire scan. Require at least 3, 5 or 10 examples
# elsewhere and at least 95% agreement before making a prediction.
def groups(k):
    for i,r in enumerate(data):
        v=r[k] if isinstance(r[k],tuple) else (r[k],)
        if set(v).intersection(('','?','edge','unrated','no previous')):
            continue
        peers=[j for j,t in enumerate(data) if r[k]==t[k] and r['scan']!=t['scan']]
        if len(peers)>=3:
            yield i,peers

tests={k:list(groups(k)) for k in fields}
def assess(y):
    results={}
    for k,g in tests.items():
        valid=[]
        for i,peers in g:
            n=len(peers)
            a=sum(y[j] for j in peers)
            if 20*max(a,n-a)>=19*n:
                valid.append((i,n,y[i]==(2*a>n)))
        for limit in (3,5,10):
            results[k,limit]={i:good for i,n,good in valid if n>=limit}
    return results

if __name__=='__main__':
    y=[r['answer']=='G87' for r in data]
    real=assess(y)
    for k,z in real.items():
        print(k,sum(z.values()),len(z))
    chosen=real['secondlast',3]
    print('secondlast, 3',Counter(data[i]['secondlast'] for i in chosen),len({data[i]['scan'] for i in chosen}))
    rand=Random(408)
    n=10000
    hits=Counter()
    for _ in range(n):
        shuffled=y.copy()
        for indices in blocks.values():
            vals=[y[j] for j in indices]
            rand.shuffle(vals)
            for i,v in zip(indices,vals):
                shuffled[i]=v
        out=assess(shuffled)
        hits['perfect']+=any(len(z)>=len(chosen) and all(z.values()) for z in out.values())
        hits['at least 95%']+=any(len(z)>=len(chosen) and 20*sum(z.values())>=19*len(z) for z in out.values())
    print(n,hits)

    from contrast import predict,pair
    indexed={r['ink']:r for r in data}
    triples=[r for r in rows(HERE/'contrast.tsv') if r['frame']=='False' and r['x'] in pair and r['tight']=='True']
    for r in triples:
        prev=indexed.get(r['ink'],{}).get('last','')
        r['connected']=prev or r['before']
    for key in ('baseline','before','connected'):
        for r,p in zip(triples,predict(triples,() if key=='baseline' else (key,))):
            r[key+'_prediction']=p
            if key=='baseline':
                r[key]=p
        print(key, sum(r[key+'_prediction']==r['x'] for r in triples),len(triples))

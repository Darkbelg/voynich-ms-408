"""Look across all lengths for a repeated opener followed by two distinct forms in both orders."""
from test import pairs,save,show,words,marks,pages,defaultdict,Counter,statistics,random
L,X,Z='◉●★✚','◇▲■●●★✚','◇▲■●★✚'
def triples(mode):
    last=None
    for f,n,row,end,x,y,a,d in pairs('book' if mode=='internal' else mode):
        s,r=show(x),show(y)
        if last:
            pn,pr,pred,target,pa,pd=last
            if (n,row,s)==(pn,pr,target) and pa<a<=pd:
                if mode!='internal' or (words[pa]['after']==words[pd]['after']=='clear'):
                    yield n,row,pred,s,r,marks[pa][0][2],marks[d][-1][2]
        last=n,row,s,r,a,d
def measure(mode,draws=1999):
    data=list(triples(mode))
    groups=defaultdict(list)
    lefts=defaultdict(set)
    for n,row,a,x,z,start,stop in data:
        groups[n,x].append((a,z))
        lefts[a].add(x)
    rng=random.Random(408202601)
    # A X Z and A Z X both require A X and A Z to be among the fixed left pairs.
    possible=set()
    for (n,x),batch in groups.items():
        dest={z for a,z in batch}
        for a in set(l for l,z in batch):
            if a!=x:
                for z in lefts[a]&dest:
                    if z!=x and z!=a:possible.add((a,x,z))
    possible={t for t in possible if (t[0],t[2],t[1]) in possible}
    batches=[]
    for (n,x),batch in groups.items():
        u,v=zip(*batch)
        if any((a,x,z) in possible for a in set(u) for z in set(v)):
            batches.append((pages[n]['component'],x,u,list(v)))
    def count(swap):
        results=defaultdict(set)
        freqs=Counter()
        for leaf,x,u,v in batches:
            if swap:rng.shuffle(v)
            for a,z in zip(u,v):
                t=a,x,z
                if t in possible:
                    results[t].add(leaf)
                    freqs[t]+=1
        stats=Counter(any_order=0,two_leaves=0,four_leaves=0,four_sites_each=0,selected=0)
        examples=[]
        for (a,x,z),p in results.items():
            if x>=z:continue
            q=results.get((a,z,x),set())
            if not q:continue
            stats['any_order']+=1
            if len(p|q)>1:stats['two_leaves']+=1
            if min(len(p),len(q))>=2 and len(p|q)>=4:stats['four_leaves']+=1
            depth=min(freqs[a,x,z],freqs[a,z,x])
            if depth>=4:stats['four_sites_each']+=1
            if a==L and {x,z}=={X,Z}:stats['selected']=depth
            if not swap:examples.append(dict(mode=mode,left=a,first=x,second=z,forward=freqs[a,x,z],reverse=freqs[a,z,x],first_leaves=len(p),second_leaves=len(q),union=len(p|q)))
        return stats,examples
    real,examples=count(False)
    samples=[count(True)[0] for i in range(draws)]
    rows=[]
    for k,m in real.items():
        values=[a[k] for a in samples]
        rows.append(dict(mode=mode,triples=len(data),test=k,observed=m,mean=round(statistics.mean(values),4),ge=sum(t>=m for t in values),trials=draws))
    print(mode,rows,flush=True)
    return rows,examples
if __name__=="__main__":
    summary=[];examples=[]
    for mode in ('book','strict','internal','join'):
        rows,ex=measure(mode)
        summary+=rows
        examples+=ex
    save('reversal.tsv',summary)
    save('reversal-examples.tsv',examples)
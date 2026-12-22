"""Recheck the two popular continuations with more of the writing held constant."""
from follow import T, pairs, show, save, Counter, defaultdict, random, statistics
def compare(data,mode,restriction,draws=1999):
    train=defaultdict(Counter)
    test=[]
    for f,n,row,end,x,y,a,d in data:
        if len(x)!=5:continue
        if f<=2:train[show(x)][show(y)]+=1
        else:test.append((n,end,show(x),show(y)))
    choices=sorted(x for x,c in train.items() if all(c[t] for t in T))
    bins=defaultdict(list)
    byleft=defaultdict(Counter)
    for n,end,x,y in test:
        key=(n,end)
        if restriction in ('length','length+head','length+boundary','length+three'):key+=(len(y),)
        if restriction in ('head','length+head','boundary','length+boundary'):key+=(y[0],)
        if restriction in ('boundary','length+boundary'):key+=(x[-1],)
        if restriction in ('three','length+three'):key+=(y[:3],)
        bins[key].append((x,y))
        byleft[x][y]+=1
    sites=[dict(mode=mode,left=x,train_X=train[x][T[0]],train_Y=train[x][T[1]],
                test_X=byleft[x][T[0]],test_Y=byleft[x][T[1]],total_test=sum(byleft[x].values())) for x in choices]
    rng=random.Random(408202612)
    work=[]; mobile=0
    for b in bins.values():
        u,v=zip(*b)
        if not (set(v)&set(T) and set(choices)&set(u)):continue
        if len(set(u))>1 and len(set(v))>1:mobile+=sum(x in choices and y in T for x,y in b)
        work.append((tuple(choices.index(x) if x in choices else -1 for x in u),[1 if y==T[0] else 2 if y==T[1] else 0 for y in v]))
    def measure(shuffle):
        flags=[0]*len(choices);n=0
        for u,v in work:
            if shuffle:rng.shuffle(v)
            for x,y in zip(u,v):
                if x>=0 and y:
                    flags[x]|=y
                    n+=1
        return flags.count(3), n
    both,either=measure(False)
    a,b=zip(*(measure(True) for i in range(draws)))
    return dict(mode=mode,restriction=restriction,choices=len(choices),both=both,mean_both=round(statistics.mean(a),3),
                ge_both=sum(t>=both for t in a),either=either,mean_either=round(statistics.mean(b),3),
                ge_either=sum(t>=either for t in b),mobile_hits=mobile,trials=draws),sites
out=[];all_choices=[]
for mode in ('book','strict'):
    data=list(pairs(mode))
    for k in ('scan','length','head','boundary','three','length+head','length+boundary','length+three'):
        result,sites=compare(data,mode,k)
        out.append(result)
    all_choices.extend(sites)
save('reuse.tsv',out)
save('reuse-sites.tsv',all_choices)

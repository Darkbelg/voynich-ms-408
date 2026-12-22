"""Exploratory follow-up. Does a matching neighbour help separate the two common continuations?"""
from test import *
from itertools import groupby

T=('◇▲■●●★✚','◇▲■✦▼▼▷')
five=('■●●★✚','□◆●★✚','▲■●●✚','◆●●★✚','◉●●★✚')
def separate(mode, data, side, trials=1999, T=T):
    # Train direction on one set of leaves. Score raw accuracy and a class-balanced contrast.
    train=defaultdict(Counter)
    samples=[]
    for f,n,i,end,x,y,a,d in data:
        if side=='after':x,y=y,x
        if show(y) not in T:continue
        if f<=2:train[show(x)][show(y)]+=1
        else:samples.append((n,i,end,show(x),show(y),a,d))
    X,Y=T
    counts=[sum(k[t] for k in train.values()) for t in T]
    def direction(x):
        a,b=train[x][X]*counts[1],train[x][Y]*counts[0]
        return int(a>b)-int(a<b)
    groups=defaultdict(list)
    for n,i,end,x,y,a,d in samples:
        groups[n,end].append((direction(x), y))
    rand=random.Random(4082026)
    def score(shuffle):
        s=[0,0]
        for group in groups.values():
            g=list(group)
            if shuffle:rand.shuffle(g)
            for (p,_),(_,y) in zip(group,g):
                s[int(y==Y)]+= (1+p if y==X else 1-p)/2
        return sum(t/nt for t,nt in zip(s,tests))/2
    tests=[sum(y==t for n,i,end,x,y,a,d in samples) for t in T]
    obs=score(False)
    baseline=sorted(score(True) for _ in range(trials))
    return dict(mode=mode,neighbour=side,train_X=counts[0],train_Y=counts[1],test_X=tests[0],test_Y=tests[1],
        no_preference=sum(direction(x)==0 for n,i,end,x,y,a,d in samples),balanced=round(obs,5),mean=round(statistics.mean(baseline),5),
        low=round(baseline[int(.025*trials)],5),high=round(baseline[int(.975*trials)],5),ge=sum(t>=obs for t in baseline),trials=trials)
def alternative(data,mode,trials=999):
    # Do both preferred partners return on other leaves even for a newly chosen left?
    groups=defaultdict(list);counts=defaultdict(Counter)
    for f,n,i,end,x,y,a,d in data:
        if len(x)!=5:continue
        if f<=2:counts[show(x)][show(y)]+=1
        else:groups[n,end].append((show(x),show(y)))
    top={x for x,c in counts.items() if all(c[t] for t in T)}
    rand=random.Random(20261221)
    def measure(swap):
        matches=defaultdict(Counter)
        for group in groups.values():
            others=list(group)
            if swap:rand.shuffle(others)
            for (x,_),(_,y) in zip(group,others):
                if x in top:matches[x][y]+=1
        return sum(all(c[t] for t in T) for c in matches.values()),sum(sum(c[t] for t in T) for c in matches.values())
    observed=measure(False)
    samples=[measure(True) for _ in range(trials)]
    a,b=zip(*samples)
    return dict(mode=mode,beginnings=len(top),test_pairs=sum(x in top for group in groups.values() for x,_ in group),
        both=observed[0],mean_both=round(statistics.mean(a),3),ge_both=sum(t>=observed[0] for t in a),
        either=observed[1],mean_either=round(statistics.mean(b),3),ge_either=sum(t>=observed[1] for t in b),trials=trials,
        choices=' '.join(sorted(top)))
if __name__=='__main__':
    tests=[];returned=[]; table=[]; odd=[]
    for mode in ('book','strict','clear','join'):
        data=list(pairs(mode))
        returned.append(alternative(data,mode))
        for t in five:
            nxt=Counter(show(y) for f,n,i,end,x,y,a,d in data if show(x)==t)
            table.append(dict(mode=mode,left=t,all=sum(nxt.values()),distinct=len(nxt),X=nxt[T[0]],Y=nxt[T[1]]))
        for side in ('before','after'):
            tests.append(separate(mode,data,side))
        if mode=='book':
            for n,page in pages.items():
                for row,ws in layout[str(n)]['rows'].items():
                    text=''.join('?' if m[6]=='1' or m[11]=='1' else m[5] for w in ws for m in marks[w])
                    prefix='◇▲□◆●●★✚◇▲■'
                    if prefix in text:odd.append(dict(scan=n,row=row,line=text))
    save('neighbours.tsv',tests);save('returns.tsv',returned);save('five.tsv',table);save('prefix.tsv',odd)

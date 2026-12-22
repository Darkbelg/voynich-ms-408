"""Audit whether the following run distinguishes the two seven-guide continuations."""
from follow import T, five, pairs, show, separate, save, marks, Counter, defaultdict, random, statistics, pages
X,Y=T
def test_side(data,side='after',hold={3,4},mode='all',trials=999):
    groups=defaultdict(list)
    train=defaultdict(Counter)
    samples=[]
    for f,n,i,end,x,y,a,d in data:
        if side=='after':x,y=y,x
        x,y=show(x),show(y)
        if y not in T:continue
        if mode=='others' and x in T:continue
        if mode=='unlike' and (x[:3]=='◇▲■' or x.endswith(('★✚','▼▷'))):continue
        if f in hold:samples.append((n,i,end,x,y,a,d))
        else:train[x][y]+=1
    counts=[sum(k[t] for k in train.values()) for t in T]
    def direction(x):
        a,b=train[x][X]*counts[1],train[x][Y]*counts[0]
        return int(a>b)-int(a<b)
    for n,i,end,x,y,a,d in samples:
        k=(n,end,len(x) if mode=='length' else 0)
        groups[k].append((direction(x), y))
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
    if mode=='all' and hold=={3,4}:
        vals=[]
        for x in sorted({s[3] for s in samples},key=lambda x:(-sum(1 for s in samples if s[3]==x),x)):
            vals.append(dict(neighbour=x,train_X=train[x][X],train_Y=train[x][Y],choice={1:'X',-1:'Y',0:'tie'}[direction(x)],
                test_X=sum(s[3:5]==(x,X) for s in samples),test_Y=sum(s[3:5]==(x,Y) for s in samples)))
        save('choices-'+side+'.tsv',vals)
        save('cases-'+side+'.tsv',[dict(scan=n,row=i,first=marks[a][0][2],last=marks[d][-1][2],neighbour=x,
              actual='X' if y==X else 'Y',choice={1:'X',-1:'Y',0:'tie'}[direction(x)]) for n,i,end,x,y,a,d in samples])
    return dict(mode=mode,holdout=''.join(map(str,sorted(hold))),side=side,n=len(samples),
       calls=sum(direction(x)!=0 for n,i,end,x,y,a,d in samples),
       correct=sum(direction(x)==(1 if y==X else -1) for n,i,end,x,y,a,d in samples),
       balanced=round(obs,5),mean=round(statistics.mean(baseline),5),ge=sum(t>=obs for t in baseline),draws=trials)
data=list(pairs('book'))
results=[]
for side in ('before','after'):
    for m in ['all','others','unlike','length']:
        results.append(test_side(data,side,mode=m))
    for f in range(5):results.append(test_side(data,side,{f}))
save('contrast.tsv',results)

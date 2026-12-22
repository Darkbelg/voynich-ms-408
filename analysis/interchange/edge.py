"""Exploratory test of a single outline after X and Y, including an unsegmented check."""
from follow import T, pairs, show, save, marks, words, pages, Counter, defaultdict, random, statistics
from test import layout
from itertools import groupby
X,Y=T
def cases(mode):
    if mode=='segments':
        for n in range(3,206):
            for row,order in layout[str(n)]['rows'].items():
                for seg,ws in groupby(order,lambda w:words[w]['segment']):
                    if int(seg)>=900 or (n,seg)==(130,'79'):continue
                    ms=[z for w in ws for z in (marks[w] or [None])]
                    text=''.join('?' if z is None or z[6]=='1' or z[11]=='1' else z[5] for z in ms)
                    for i in range(len(ms)-7):
                        if text[i:i+7] in T and text[i+7]!='?':
                            yield n,row,text[i:i+7],text[i+7],ms[i][2],ms[i+7][2]
    else:
        for f,n,row,end,x,y,a,d in pairs('book' if mode=='no_echo' else mode):
            if show(x) not in T or (mode=='no_echo' and show(y) in T):continue
            yield n,row,show(x),show(y)[0],marks[a][0][2],marks[d][0][2]
def compare(mode,subset):
    data=[d for d in cases(mode) if int(pages[d[0]]['fold']) in subset]
    if mode=='segments' and subset=={0,1,2,3,4}:
        save('edge-sites.tsv',[dict(scan=n,row=i,sequence=x,next=y,start=a,following=b) for n,i,x,y,a,b in data])
    tab=defaultdict(Counter)
    for n,i,x,y,a,b in data:tab[n][x,y=='◇']+=1
    def totals(c):
        return [c[X,True],c[X,False],c[Y,True],c[Y,False]]
    a,b,c,d=totals(sum(tab.values(),Counter()))
    ex=Counter();both=[]
    for n,r in tab.items():
        p,q,t,u=totals(r)
        if p+q and t+u:
            both.append(n)
            ex['high' if p*u>q*t else 'low' if p*u<q*t else 'tie']+=1
    return dict(mode=mode,folds=''.join(map(str,sorted(subset))),X_next_diamond=a,X_all=a+b,Y_next_diamond=c,Y_all=c+d,
        X_rate=round(a/(a+b),4),Y_rate=round(c/(c+d),4),both_scans=len(both),more_X=ex['high'],more_Y=ex['low'],tied=ex['tie'])
out=[]
for mode in ('segments','book','no_echo','clear','join','strict'):
    for subset in [{0,1,2},{3,4},{0,1,2,3,4}]:
        out.append(compare(mode,subset))
save('edge.tsv',out)
# Conditional on the very next guide, does the full neighbouring run still help?
data=list(pairs('book'))
tr=defaultdict(Counter)
te=[]
for f,n,i,end,x,y,a,d in data:
    if show(x) not in T:continue
    if f<3:tr[show(y)][show(x)]+=1
    else:te.append((n,end,show(y),show(x)))
total=sum(tr.values(),Counter())
def value(y):
    delta=tr[y][X]*total[Y]-tr[y][Y]*total[X]
    return (delta>0)-(delta<0)
def score(k):
    return sum((1+(1 if x==X else -1)*choice)/2/(191 if x==X else 123) for x,choice in k)/2
assert Counter(x for n,end,y,x in te)=={X:191,Y:123}
obs=score([(x,value(y)) for n,end,y,x in te])
groups=defaultdict(list)
for n,end,y,x in te:groups[n,end,y[0]].append((x,value(y)))
rng=random.Random(4082026)
results=[]
for j in range(1999):
    cases2=[]
    for group in groups.values():
        ps=[p for x,p in group];rng.shuffle(ps)
        cases2.extend((x,p) for (x,_),p in zip(group,ps))
    results.append(score(cases2))
save('conditional.tsv',[dict(observed=obs,mean=statistics.mean(results),ge=sum(t>=obs for t in results),trials=len(results))])

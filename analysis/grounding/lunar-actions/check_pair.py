"""Exploratory comparison. Groups in a circular band vs neighbouring captions."""
from elsewhere import *
import random
fign=co.defaultdict(list)
for r in read('label_test.tsv'):
    if r['kind']=='figure':fign[r['wheel']].append(r)
bandpairs=co.defaultdict(list)
for (f,n),rs in bands.items():
    for a,b in zip(rs,rs[1:]+rs[:1]):
        if a['known']==b['known']=='1':
            bandpairs[a['signs'],b['signs']].append((f,a['run'],b['run']))
labels={f:[(r['signs'],r['runs']) if r['valid']=='1' and len(r['runs'].split())==1 else ('?','') for r in group] for f,group in fign.items()}
def overlaps(ls,reverse=False):
    for f,sub in ls.items():
        for (a,i),(b,j) in zip(sub,sub[1:]):
            pair=(b,a) if reverse else (a,b)
            for x,k,l in bandpairs.get(pair,[]):
                if panels[f]==panels[x]:continue
                yield dict(first=f,left=i,right=j,band=x,run1=k,run2=l,forms=a+' '+b,length=len(a+b),reverse=int(reverse))
results=list(overlaps(labels))+list(overlaps(labels,True))
for r in results:print(r)
save('paired.tsv',results)
def display(h):
    return h['signs'] if h['clean'] else '?'
P='✚■●▲★✚';Q='▲■●▲★✚'
print('full across raw scan order')
for n,rs in inv.items():
    for i,(a,b) in enumerate(zip(rs,rs[1:])):
        if (display(a),display(b)) in ((P,Q),(Q,P)):print(n,a['run'],b['run'],a['signs'],b['signs'])
print('runs of second',[(a['run'],a['box']) for n,rs in inv.items() if 127<=n<=134 for a in rs if display(a)==Q])
print('all band bigrams eligible',sum(map(len,bandpairs.values())))
print('all eligible label label',sum(a[0]!='?' and b[0]!='?' for s in labels.values() for a,b in zip(s,s[1:])))
rng=random.Random(67)
def shuffle():
    # Keep uncertain or compound positions in place, randomise within each wheel
    out={}
    for f,sub in labels.items():
        known=[x for x in sub if x[0]!='?'];rng.shuffle(known)
        out[f]=[known.pop() if x[0]!='?' else x for x in sub]
    return out
distr=co.Counter(max((r['length'] for r in overlaps(shuffle())),default=0) for i in range(5000))
print(distr)

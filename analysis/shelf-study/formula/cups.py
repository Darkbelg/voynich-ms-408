"""Count adjacent runs with the photographed 1-2-1 cup pattern, pooling tips."""
from test import *
rows=load(True)
def count(r,j,k):
    s=r.base[j:k]
    if ok(r,j,k) and s[:3]==('G1','G87','G3') and s[-2:]==('G64','G75') and s[3:-2]==('G296',)*(k-j-5) and k-j in (6,7):
        return k-j-5
hits=[]
for r in rows:
    loc=list(r.groups)
    n=[count(r,j,k) for j,k in loc]
    for i in range(len(n)-1):
        if n[i:i+2]==[1,2]:
            triple=n[i:i+3]==[1,2,1]
            x,y=loc[i][0],loc[i+1+int(triple)][1]
            hits.append(dict(scan=r.s,domain=r.d,third=int(triple),locus=locus(r,x,y)))
print('1-2',Counter(q['domain'] for q in hits),'1-2-1',Counter(q['domain'] for q in hits if q['third']))
table(HERE/'cups.tsv',hits)
rng=random.Random(419)
samples=[]
for r in rows:
    a=[count(r,j,k) for j,k in r.groups]
    if 1 in a and 2 in a:
        ix=[i for i,(j,k) in enumerate(r.groups) if 0<i<len(a)-1 and ok(r,j,k)]
        samples.append((a,ix))
def score_cups():
    pairs=triples=0
    for a,ix in samples:
        seq=a.copy()
        p=[seq[i] for i in ix];rng.shuffle(p)
        for i,v in zip(ix,p):seq[i]=v
        for i in range(len(seq)-1):
            pairs+=seq[i:i+2]==[1,2]
            triples+=seq[i:i+3]==[1,2,1]
    return pairs,triples
controls=[score_cups() for i in range(499)]
for actual,sims in zip((len(hits),sum(q['third'] for q in hits)),zip(*controls)):
    print(actual,sum(sims)/499,(1+sum(v>=actual for v in sims))/500)
# Direction check for the same two choices.
adj=Counter()
for r in rows:
    a=[count(r,j,k) for j,k in r.groups]
    adj.update((i,j) for i,j in zip(a,a[1:]) if i and j)
print('adjacent counts',adj)

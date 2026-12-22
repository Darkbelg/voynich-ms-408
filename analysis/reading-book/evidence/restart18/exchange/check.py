"""Brute-force small-pool verification and consistency checks."""
from test import *
from itertools import product, permutations
def draws(a,b):
    if a is b:return list(permutations(a.elements(),2))
    return list(product(a.elements(),b.elements()))
def brute(a,b,c,d):
    l,r=draws(a,c),draws(b,d)
    n=sum(x==w and y==z and x!=y for (x,z),(y,w) in product(l,r))
    assert abs(marginal(a,b,c,d)-n/(len(l)*len(r)))<1e-10
for a,b in product([Counter('xxy'),Counter('yzzx')],repeat=2):
    for c,d in product([a,Counter('xxy')],[b,Counter('yyz')]):brute(a,b,c,d)
for a in [Counter([('x','y'),('x','y'),('y','x'),('x','x')])]:
    for b in [a,a.copy(),Counter([('a','b'),('y','x')])]:
        z=draws(a,b)
        assert abs(sum(x==w and y==u and x!=y for (x,y),(u,w) in z)/len(z)-paired(a,b))<1e-10
for m in ('book','px'):
    samples=list(table(HERE/(m+'-questions.tsv')))
    matches=[r for r in samples if r['reverse']=='1']
    assert len(matches)==(11 if m=='book' else 6)
    for r in samples:
        assert r['row1']!=r['row2'] and r['scan1']==r['scan2'] and r['left1']==r['left2'] and r['right1']==r['right2']
        assert all(0<=float(r[k])<=1 for k in ('loose','intact','oneflank'))
        if r['reverse']=='1':assert r['A1']==r['B2'] and r['A2']==r['B1'] and r['A1']!=r['B1']
rr=list(table(HERE/'context.tsv'))
def seq(i,j,k):
    return [t['assignment'] for t in rr if t['first']==str(i) and j<=int(t['ink'])<=k]
assert seq(137014029,137014029,137014041)==seq(137022010,137022001,137022013)
assert len(seq(137014029,137014029,137014041))==13
print('Pair tables, exact small-pool exchanges and f76r repeat verified')

from root import *
rr=load(True)
labs=list(assigned(rr))
table(D/'labels.tsv',labs)
print(len(rr),sum(len(r.m) for r in rr),Counter((r.d,r.k) for r in rr))
for s in ('fit','holdout'):
 q=[r for r in rr if (r.s in HOLD)==(s=='holdout')]
 c,d=roots(q)
 print(s,c,[(k,d[tuple(k.split())]) for k in ('G2 G75','G87 G3b','G87 G3b G87 G54')])
 for f in (True,False):
    z=[r for r in q if r.d=='stars' and r.star==f and r.k=='line' and r.n>1]
    print(s,len(z),Counter(r.strict[0] for r in z).most_common(8))
    if s=='holdout':
        print([(r.s,r.n,r.first,slug(r.strict[:5]),bbox(r.m[:4])) for r in z if r.strict[0]=='G7b'][:5])
for x in labs:
 if x['scan']==180 and (x['object'] in ('F203','F204') or x['alt'] in ('F203','F204') or int(x['box'].split(',')[1])>2000):
    print(x['object'],x['alt'],x['row'],x['box'],x['actual'],x['assigned'])
print(len(labs))

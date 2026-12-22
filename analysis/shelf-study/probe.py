from corpus import *
rr=load()
for s in (4,7,74,175,177,132,133,134,126):
 q=[r for r in rr if r.s==s]
 print(s,[(r.k,r.n,len(r.m),bbox(r.m)) for r in q if r.k=='ring'])
 for r in q:
    if s in (4,7,74) and r.k=='line' and r.n<=2:print(r.n,r.strict[:10],list(r.groups.items())[:2],sorted(r.trial)[:3])
    if r.k=='label' and s in (4,74,175,177): print(r.n,bbox(r.m),slug(r.strict))
for length in range(1,7):
 a=[r for r in rr if r.d=='stars' and r.k=='line' and r.n>1]
 b=[r for r in a if r.star]
 x=Counter(r.strict[:length] for r in b if len(r.m)>=length and ok(r,0,length))
 y=Counter(r.strict[:length] for r in a if not r.star and len(r.m)>=length and ok(r,0,length))
 print(len(b),len(a)-len(b),[(slug(t),n,y[t]) for t,n in x.most_common(6)])
print('variants',Counter(m[2] for r in rr for m in r.m if m[2]))

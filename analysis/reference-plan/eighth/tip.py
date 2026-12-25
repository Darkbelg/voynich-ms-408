from stream import *
goal=('G87','G3')
matches=[]
for s in sorted(p):
    for line in f.book[s]:
        if not line:continue
        for g in c.units([line]):
            if not clean(g) or key(g) not in [goal+extra,goal+(y,)]: continue
            matches.append(dict(kind=line[0].kind,form='long' if len(g)==5 else 'short',tip=g[1].strict,**describe([g])))
c.save(d/'tip.tsv',matches)
for zone in [(135,136),(135,154),(1,206)]:
    z=[r for r in matches if zone[0]<=r['other']<=zone[1]]
    print(zone,Counter((r['form'],r['tip']) for r in z))

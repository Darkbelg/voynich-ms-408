from ..model import book,HERE,rows,write
from collections import defaultdict
ps=book()
rr=rows(ps)
for s,a,b in [(140,140035022,140035040),(146,146032029,146033013),(152,152007034,152007052)]:
    locations=[dict(file=ps[s-1]['source'],ink=t.ink,box=' '.join(map(str,t.box)))
        for r in rr[s] for t in r.sites if a<=t.ink<=b]
    write(HERE/'carry'/f's{s}'/'locations.tsv',locations)
    print(s,len(locations))

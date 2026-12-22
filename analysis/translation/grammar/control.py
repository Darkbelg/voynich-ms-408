"""Exploratory test for the sense 'and' with fixed predecessor ending and opening stem."""
import random,collections,statistics,math
from test import load,select,save,G1,G87,s,strict
rows=load()
labels=select(rows)
rng=random.Random(408)
out=[]
for variant in [False, True]:
    names={strict(r.marks) if variant else r.seq for d,(r,c) in labels.items() if c=='clear'}
    for div in ('index','trial'):
        sites=[]
        for r in rows:
            if r.kind!='line': continue
            chunks=r.chunks(div)
            for x,(i,j,q) in enumerate(chunks):
                if not x:continue
                l,k,p=chunks[x-1]
                if '?' in p or '?' in q:continue
                if variant: q,p=strict(r.marks[i:j]),strict(r.marks[l:k])
                tri=q[:1]==G1
                stem=q[int(tri):]
                if stem not in names or stem[:1]!=G87 or p==stem:continue
                sites.append((r.scan,p[-1],stem[1],int(tri),int(p in names)))
        for hold in [1,2,3]:
            groups=collections.defaultdict(list)
            for site in sites:groups[site[:hold]].append(site[3:])
            n=sum(t for *_,t,a in sites)
            a=sum(t*o for *_,t,o in sites)
            b=sum((1-t)*o for *_,t,o in sites)
            movable=[g for g in groups.values() if len(set(t for t,x in g))>1 and len(set(x for t,x in g))>1]
            fixed=a-sum(o*t for g in movable for t,o in g)
            # Sample which predecessors fall on prefixed runs, holding counts fixed in each stratum.
            strata=[([x for t,x in g],sum(t for t,o in g)) for g in movable]
            results=sorted(fixed+sum(sum(rng.sample(opts,k)) for opts,k in strata) for _ in range(999))
            out.append(['strict' if variant else 'base',div,hold,len(sites),n,a,len(sites)-n,b,len(strata),sum(len(g) for g in movable),round(statistics.mean(results),2),results[24],results[974],sum(k>=a for k in results)])
save('coordination.tsv','variants division fields sites prefixed after_label bare after_label_bare movable_sets movable_sites mean_prefixed_after_label low high tied_or_better',out)
for r in out:print(*r)

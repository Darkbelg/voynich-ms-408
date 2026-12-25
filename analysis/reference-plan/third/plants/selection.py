"""Exploratory count of firsts using the longest unsegmented match."""
from check import *
q={(r['mode'],r['vessel'],int(r['scan'])):int(r['length']) for r in read(P/'longest.tsv')}
table=[]
for mode in ('base','detail'):
    best={n:max(q[mode,v,n] for v in vs) for n in large}
    choose={(v,n):q[mode,v,n]==best[n] and sum(q[mode,u,n]==best[n] for u in vs)==1 for v in vs for n in large}
    for same in (False,True):
        for omit in ('none','F212','F094','F212 F094'):
            perm=[sum(choose[v,n] for v,u in zip(pairs,us) for f,n in pairs[u] if f not in omit) for us in itertools.permutations(pairs)
                   if not same or all(vs[v]==vs[u] for v,u in zip(pairs,us))]
            table.append([mode,int(same),omit,perm[0],round(sum(perm)/len(perm),4),max(perm),sum(z>=perm[0] for z in perm),len(perm)])
save('selection','mode within_scan omit observed mean maximum at_least_observed permutations',table)

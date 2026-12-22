"""Count rotation families before and after a permissive test of leading G1.
Slants, internal signs, gaps and the unaltered form remain recorded in the output.
"""
from triples import windows, inband, tup, report, save, by, D, C, A, index
from collections import defaultdict

def canon(t):
    return min(t,t[1:]+t[:1],t[2:]+t[:2])
def variant(k,rule):
    return k[1:] if rule=='G1' and k.startswith('◇') and len(k)>1 else k
def cases(rule):
    instances=defaultdict(list)
    for t in windows:
        v=tuple(variant(k,rule) for k in tup(t))
        if len(set(v))!=3:continue
        instances[canon(v)].append((t,v))
    return instances
def joined(t):
    return ' '.join(map(str,t))
stats=[];hits=[];detail=[]
for mode in ('as indexed','G1'):
    rows=cases(mode)
    for key,values in rows.items():
        tset={v for t,v in values}
        if key in (canon((D,C,A)),canon((C,D,A))):
            for t,v in values:
                detail.append(dict(rule=mode,compared=joined(v),**report(t)))
        if len(tset)<3:continue
        hits.append(dict(rule=mode,sequence=joined(key),length=sum(map(len,key)),count=len(values),
                scans=len({index[t[0]]['n'] for t,v in values}),on_wheel=int(any(t[0] in inband for t,v in values)),
                places=' | '.join(index[t[0]]['p']+' '+joined(t)+' '+joined(tup(t))for t,v in values)))
    for l in [0,10,12,14,15,16]:
        for area in ['all','wheel']:
            groups=[values for k,values in rows.items() if sum(map(len,k))>=l and (area=='all' or any(t[0] in inband for t,v in values))]
            def count(scans,min_rot):
                return sum(len({v for t,v in values})>=min_rot and len({index[t[0]]['n'] for t,v in values})>=scans for values in groups)
            stats.append(dict(rule=mode,min_length=l,scope=area,families=len(groups),two_orders_two_scans=count(2,2),three_orders=count(1,3),three_orders_three_scans=count(3,3)))
for x in [D,C,A]:
    print(x,len(by[x]),'leading G1',len(by['◇'+x]))
print('both orientations',[(r['rule'],r['panel'],r['sequence'],r['internal'])for r in detail])
print('all orders',len(hits),sorted([(r['length'],r['sequence'])for r in hits],reverse=True)[:10])
save('return/cycle-counts.tsv',stats)
save('return/three-orders.tsv',hits)
save('return/rotation-test.tsv',detail)

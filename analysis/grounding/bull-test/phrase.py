"""Use the census of display.cjs and the original indexed band order. Run census.make() first."""
from collections import defaultdict
from census import A, B, AB, rows

C, D = '◆●■✦▼▼▷', '★✦◈'
rings = {r['run']: r for r in rows('../centres/rings.tsv')}
groups = defaultdict(list)
for r in rows('inventory.tsv'):
    w = r['run']
    wheel = rings.get(w)
    k = (wheel['folio'], wheel['band']) if wheel else (int(r['scan']), int(r['segment']))
    # Block comparisons across excluded runs. Keep display variants as rendered.
    p = '?' if r['flags'] or '1' in r['tentative'] or '?' in r['signs'] else r['signs']
    if wheel:
        assert (p != '?') == bool(int(wheel['known']))
    groups[k].append((p,w))
pairs = []
wheel_occ = defaultdict(list)
for key, line in groups.items():
    band = isinstance(key[0],str)
    if band:
        assert [w for p,w in line] == [w for w,a in rings.items() if (a['folio'],a['band']) == key]
    around = [line[-1] if band else ('?', '')] + line + [line[0] if band else ('?', '')]
    for i,(p,w) in enumerate(line):
        if p == '?':
            continue
        prev, nxt = around[i][0], around[i+2][0]
        if band:
            wheel_occ[p].append((key,w,prev,nxt))
        pairs.append((p,nxt,key,w,prev,around[i+2][1]))
for p in (A,B,C,D):
    print(p, 'book', sum(t[0]==p for t in pairs), 'bands',len(wheel_occ[p]))
    print(*wheel_occ[p],sep='\n')
for p,q in [(C,A),(A,B),(B,D),(A,A),(B,B)]:
    print('pair',p,q,[(k,w,v) for a,b,k,w,_,v in pairs if (a,b)==(p,q)])
for p,q,k,w,prev,v in pairs:
    if q=='?':
        continue
    if (len(p+q)==11 and sum(a!=b for a,b in zip(p+q,AB))<=1) or (p+q).startswith(AB[:10]):
        print('near',p,q,k,w,v)
two = [L for L in wheel_occ.values() if len(L)==2 and L[0][0][0]!=L[1][0][0]]
print('exactly twice, distinct wheels',len(two))
for i in [2,3]:
    valid = [L for L in two if all(t[i]!='?' for t in L)]
    print('side',i,'eligible',len(valid),'shared',[L for L in valid if L[0][i]==L[1][i]])

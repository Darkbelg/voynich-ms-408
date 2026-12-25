"""Enumerate choices for each planet with arbitrary order within a sign."""
from itertools import combinations
def solutions(masks,blank,req,d,signs):
    # For any subset of rulers we must have at least as many eligible slots as degrees.
    # This is sufficient by Hall's theorem applied to copies of each ruler.
    order=sorted(req,key=lambda p:len(d[p]))
    masks_array={k:tuple(masks[k][s]|blank[s] for s in signs) for k in set().union(*d.values())}
    needs={p:tuple(req[p][s] for s in signs) for p in order}
    positions=range(len(signs))
    # Memoize compatibility of one set of markers and one vector of demands.
    from functools import lru_cache
    @lru_cache(maxsize=100000)
    def admits(keys,ns):
        for i in positions:
            available=0
            for key in keys:available|=masks_array[key][i]
            if available.bit_count()<ns[i]:return False
        return True
    combos=[]
    for j in range(len(order)):
        p=order[j]
        tests=[]
        for n in range(j,0,-1):
            for subset in combinations(order[:j],n):
                selected=subset+(p,)
                ns=tuple(sum(needs[q][i] for q in selected) for i in positions)
                tests.append((selected,ns))
        combos.append(tests)
    def dfs(chosen):
        j=len(chosen)
        if j==len(order):
            yield dict(chosen)
            return
        p=order[j]
        for k in d[p]:
            if k in chosen.values():continue
            chosen[p]=k
            for selected,ns in combos[j]:
                if not admits(frozenset(chosen[q] for q in selected),ns):break
            else:
                yield from dfs(chosen)
            del chosen[p]
    yield from dfs({})

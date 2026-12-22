"""Recount all pairs and evaluate exact tails using successor multiplicities."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb, isclose
from verify import read, write, BASE


def assignments(values, k):
    # For each type of successor, allocate j of its f instances to category one.
    # This adds C(j,2) + C(f-j,2) same-category hits, in C(f,j) possible ways.
    state = Counter({(0,0): 1})
    for f in Counter(values).values():
        new = Counter()
        for (used, hits), ways in state.items():
            for j in range(min(f,k-used)+1):
                new[used+j, hits+comb(j,2)+comb(f-j,2)] += ways*comb(f,j)
        state = new
    counts = {h:n for (used,h),n in state.items() if used == k}
    assert sum(counts.values()) == comb(len(values),k)
    return counts


def evaluate(rows, feature, wide, mode, continuous):
    by = defaultdict(list)
    for r in rows:
        if continuous != 'all' and r['continuous'] != continuous:
            continue
        if not (r[feature] and r[mode]) or (wide == '1' and r['wide'] != '1'):
            continue
        by[r['scan'], r['ending'] if feature == 'tip' else ''].append((r[feature], r[mode]))
    mass = Counter({0:1})
    counts = Counter()
    sites = cells = 0
    scans = set()
    for (scan,_), group in by.items():
        labels = Counter(v[0] for v in group)
        if len(labels) != 2 or len(group) < 3:
            continue
        cells += 1
        sites += len(group)
        scans.add(scan)
        for (a,x),(b,y) in combinations(group,2):
            counts[a==b,x==y] += 1
        local = assignments([v[1] for v in group], min(labels.values()))
        new = Counter()
        for h, f in local.items():
            for i, g in mass.items():
                new[i+h] += f*g
        mass = new
    expected = Fraction(sum(h*n for h,n in mass.items()),sum(mass.values()))
    observed = counts[True,True]
    tail = sum(n for h,n in mass.items() if abs(h-expected) >= abs(observed-expected))
    p = Fraction(tail,sum(mass.values()))
    return dict(feature=feature, wide=wide, continuous=continuous, mode=mode,
                scans=len(scans), cells=cells, eligible=sum(map(len,by.values())),
                sites=sites, same=observed, same_n=observed+counts[True,False],
                different=counts[False,True], different_n=counts[False,True]+counts[False,False],
                expected_same=expected, p=float(p), p_fraction=p)


def compare():
    checks = []
    for source,result in [('following','continuation'),('other-sites','other-scans')]:
        rows = read(BASE/(source+'.tsv'))
        for target in read(BASE/(result+'.tsv')):
            found = evaluate(rows,target['feature'],target['wide'],target.get('mode','next_codes'),
                             target.get('continuous','all'))
            for field,value in target.items():
                if field in ('expected_same','p'):
                    assert isclose(float(value), float(found[field]), abs_tol=1e-14, rel_tol=1e-14)
                else:
                    assert str(found[field]) == value, (field, found, target)
            checks.append(dict(source=source, **found))
    assert len(checks) == 16
    write('continuation.tsv',checks)


if __name__ == '__main__':
    compare()

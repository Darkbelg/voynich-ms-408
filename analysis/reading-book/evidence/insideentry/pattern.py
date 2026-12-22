"""Descriptive control after selecting the 12-site parallel. No width input."""
from collections import defaultdict
from follow import key, model, HERE


def main():
    rows = model.rows(model.book())
    row = next(r for r in rows[148] if r.n==18 and r.kind=='line')
    start = next(i for i,s in enumerate(row.sites) if s.ink==148018016)
    v = key(row.sites[start:start+12],False)
    strata = defaultdict(list)
    for scan,rr in rows.items():
        if scan in model.PARTS | {129,130}:
            continue
        for r in rr:
            if r.kind!='line' or r.bad:
                continue
            for i in range(len(r.sites)-11):
                m = r.sites[i:i+12]
                if m[0].seg != m[-1].seg or not all(a.codes for a in m):
                    continue
                seq = key(m,False)
                if seq[5:7] != v[5:7]:
                    continue
                gap = model.distance(m[5],m[6],'line')
                largest = gap > max(model.distance(a,b,'line') for j,(a,b) in enumerate(zip(m,m[1:])) if j!=5)
                for depth in (1,2,3):
                    if seq[6-depth:6+depth] == v[6-depth:6+depth]:
                        strata[depth,scan].append((seq[:6]==v[:6],seq[6:]==v[6:],largest))
    results = []
    for (depth,scan),m in sorted(strata.items()):
        n = len(m)
        l,r,g = map(sum,zip(*m))
        both = sum(a and b for a,b,w in m)
        h = sum(a and b and w for a,b,w in m)
        results.append(dict(depth=depth,scan=scan,n=n,left=l,right=r,both=both,expected=round(l*r/n,8),
                            largest=g,hits_largest=h,expected_largest=round(both*g/n,8)))
    model.write(HERE/'pattern.tsv',results)


if __name__ == '__main__':
    main()

"""Look up the selected parallel without the gap filter, within a fragment or crossing one turn."""
from follow import key, model, HERE, coords, points


def main():
    pages = model.book()
    rows = model.rows(pages)
    target = next(r for r in rows[148] if r.n==18 and r.kind=='line')
    start = next(i for i,s in enumerate(target.sites) if s.ink==148018016)
    v = target.sites[start:start+12]
    hits = []
    for s,rr in rows.items():
        if s in model.PARTS | {129,130}:
            continue
        p = pages[s-1]
        assert p['scan']==s
        for r in rr:
            if r.kind!='line' or r.bad:
                continue
            remainder = r.next.sites if model.trans(r) else []
            pool = r.sites + remainder
            for i,a in enumerate(r.sites):
                if a.codes!=v[0].codes:
                    continue
                m = pool[i:i+12]
                first = min(12,len(r.sites)-i)
                if key(m,False)!=key(v,False):
                    continue
                if m[0].seg != m[first-1].seg or (first<12 and m[first].seg!=m[-1].seg):
                    continue
                gaps = ['turn' if j==first else str(model.distance(l,b,'line'))
                        for j,(l,b) in enumerate(zip(m,m[1:]),1)]
                hits.append(dict(scan=s,folio=p['label'],row=r.n,window=points(m),
                                 box=coords(m[:first]),next_box=coords(m[first:]) if first<12 else '',
                                 turn=('end' if r.end else 'wrap') if first<12 else '',
                                 tags_match=int(key(v,True)==key(m,True)),
                                 tagged_sites=sum(any(t[2] for t in s.ms) for s in m),
                                 gaps=','.join(gaps),
                                 recorded_after=','.join(str(j) for j,a in enumerate(m[:-1],1)
                                                         if a.reason in ('clear','possible')),
                                 photo=str(HERE.parents[3]/p['source']),yale=p['yale']))
    model.write(HERE/'parallel.tsv',hits)


if __name__ == '__main__':
    main()

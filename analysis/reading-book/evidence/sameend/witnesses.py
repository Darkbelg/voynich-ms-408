"""Look beyond recorded divisions for the sole qualifying 12-site frame."""
from test import model, HERE, code, BOOK, Pair, sha256, banned


def main():
    assert sha256(BOOK.read_bytes()).hexdigest()=='cd89615ca876232126852a7dd942ff530d397f4c81a7c4b7e1187119c3b5a210'
    pages = model.book()
    rows = model.rows(pages)
    target, = [r for r in model.table(HERE/'open.tsv') if r['qualified']=='1']
    seq = [int(x) for x in target['sites'].split(',')]
    j = seq.index(int(target['mask']))
    base = [a for row in rows[int(target['scan'])] for a in row.sites if a.ink in seq]
    assert len(base)==12 and j==9
    def fixed(v,tags=False): return code(v[:j]+v[j+1:],tags)
    out = []
    for s,rr in rows.items():
        if s in model.PARTS | {129,130} or not 3<=s<=206: continue
        for row in rr:
            if row.kind!='line' or row.bad: continue
            for i in range(len(row.sites)-11):
                v = row.sites[i:i+12]
                if v[0].seg != v[-1].seg or fixed(v)!=fixed(base): continue
                it = Pair(row,v[:6],v[6:],False)
                obj = it.export(s,pages[s-1],'window',[])
                out.append(dict(**obj,mask=v[j].ink,at_box=' '.join(map(str,v[j].box)),
                        qualified_site=int(str(v[j].ink) in target['witnesses'].split(',')),
                        seed_overlap=int(not it.ids.isdisjoint(banned)),
                        tags_match=int(fixed(v,True)==fixed(base,True)),
                        copy=int(v[j].codes==v[3].codes) if v[j].codes else '',
                        gaps=','.join(str(model.distance(a,b,'line')) for a,b in zip(v,v[1:])),
                        recorded_after=','.join(str(k) for k,a in enumerate(v[:-1],1)
                                          if a.reason in ('clear','possible'))))
    model.write(HERE/'witnesses.tsv',out)


if __name__=='__main__':
    main()

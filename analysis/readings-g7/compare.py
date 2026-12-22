"""Audit independent assignments and test anchored comparisons."""
from frames import *
verify('lock.sha256')
verify('observations.sha256')
def readers():
    votes=defaultdict(list)
    for reader in 'abcdef':
        for a,b in zip(read(BLOCK/f'initials/{reader}.tsv'),read(BLOCK/f'initials/{reader}2.tsv'),strict=True):
            assert all(a[k]==b[k] for k in ('ink','panel','tile'))
            votes[a['ink']].append(b)
    ratings=[]
    for d in read(DES/'panel-key.tsv'):
        a,b=votes[d['ink']]
        r=rows[int(d['scan']),int(d['row'])]
        assert d['ink']==r.ink[0] and d['current']==r.marks[0]
        ratings.append(dict(**d,a=a['code'],b=b['code'],alt_a=a['alternative'],alt_b=b['alternative'],
            gap_a=a['gap'],gap_b=b['gap'],note_a=a['note'],note_b=b['note']))
    save(RES/'votes.tsv',ratings)
    print(Counter((d['current'],d['a'],d['b']) for d in ratings))
    for group in ('G7','G3'):
        print(group,Counter((d['gap_a'],d['gap_b']) for d in ratings if d['current']==group))
    def scores():
        for method in ('book','both','either','alternative','G6','unknown','broad','max'):
            for star in (1,0):
                group=[r for r in eligible('check') if r.star==star]
                hits=[]
                for r in group:
                    old=r.marks[0]=='G7'
                    pair=votes.get(r.ink[0],[])
                    yes=[x['code']=='G7' for x in pair]
                    ok=dict(book=old,both=all(yes) if pair else old,either=any(yes) if pair else old,
                            alternative=old or any(yes) or any(x['alternative']=='G7' for x in pair),
                            G6=r.marks[0] in families['cross'],unknown=old or r.marks[0]=='?',
                            broad=r.marks[0] in families['broad'],max=r.marks[0] in families['broad']|{'?'})[method]
                    if ok:hits.append(r)
                yield dict(method=method,star=star,hits=len(hits),rows=len(group),leaves=len({r.leaf for r in hits}))
    save(RES/'sensitivity.tsv',scores())
if __name__=='__main__':readers()

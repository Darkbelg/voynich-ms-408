"""Recount adjacent pairs from the published reading book, ignoring all divisions."""
import csv
import hashlib
import json
from itertools import groupby
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOOK = HERE.parents[2]
SKIP = {128, 129, 130, 132, 156, 164, 165, 171, 179, 181}
FIVE = ['G1','G87','G3','G296','G296']


def firm(site):
    if len(site) == 1 and not site[0][4] and site[0][1] != '?':
        return site[0][1]
    return None


def box(site):
    bounds = list(zip(*(x[5] for x in site)))
    return tuple(op(axis) for op, axis in zip((min, min, max, max), bounds))


def sequence(numbers):
    return ' '.join(map(str, numbers))


def pairs(pages):
    for page in pages:
        scan = page['scan']
        seen = set()
        for row, kind, runs in page['lines']:
            fragments = [(seg, list(rr)) for seg, rr in groupby(runs, key=lambda r: r[1])]
            assert len(fragments) == len({seg for seg, _ in fragments})
            for index, (seg, rr) in enumerate(fragments):
                raw = (mark for r in rr for mark in r[5])
                sites = [list(items) for _, items in groupby(raw, key=lambda mark: mark[0])]
                ids = [s[0][0] for s in sites]
                assert len(set(ids)) == len(ids) and seen.isdisjoint(ids)
                seen.update(ids)
                codes = list(map(firm, sites))
                for i in range(1, len(ids)):
                    if codes[i-1:i+1] != FIVE[-2:]:
                        continue
                    a, b = sites[i-1], sites[i]
                    five = i >= 4 and codes[i-4:i+1] == FIVE
                    nxt = sites[i+1] if i+1 < len(ids) else None
                    across = ''
                    if nxt:
                        gap = box(nxt)[0] - box(b)[2]
                        outcome = 'wide' if gap >= 20 else 'close'
                        assert (gap >= 20) == (nxt[0][5][0] - box(b)[2] >= 20)
                    else:
                        gap = ''
                        if index+1 == len(fragments):
                            outcome = 'row_end'
                        else:
                            outcome = 'fragment_edge'
                            across = fragments[index+1][1][0][5][0][0]
                    yield dict(
                        scan=scan, folio=page['label'], kind=kind, row=row, segment=seg,
                        retained=int(scan not in SKIP), five=int(five),
                        five_ids=sequence(ids[i-4:i+1]) if five else '',
                        first=ids[i-1], second=ids[i],
                        first_variant=a[0][2], second_variant=b[0][2],
                        first_box=sequence(box(a)), second_box=sequence(box(b)),
                        internal_dx=box(b)[0]-box(a)[2],
                        outcome=outcome, dx=gap, next_id=nxt[0][0] if nxt else '',
                        next_box=sequence(box(nxt)) if nxt else '',
                        next_firm=firm(nxt) if nxt else '',
                        next_status=('multiple' if len(nxt)>1 else 'tentative' if nxt[0][4]
                                     else 'open' if nxt[0][1]=='?' else 'firm') if nxt else '',
                        across_fragment_id=across,
                        book=f"{BOOK / 'index.html'}#{scan}/{ids[i]}/{b[0][3]}")


def summary(rows):
    for mode in ('all','retained'):
        for target in ('pair','five'):
            for kind in ('line','turned','ring','label','all'):
                matches = [r for r in rows if (kind=='all' or r['kind']==kind)
                           and (mode=='all' or r['retained']) and (target=='pair' or r['five'])]
                outcomes = {o:sum(r['outcome']==o for r in matches)
                            for o in ('close','wide','fragment_edge','row_end')}
                assert sum(outcomes.values()) == len(matches)
                yield dict(scans=mode, target=target, kind=kind, total=len(matches), **outcomes)


def write(name, rows):
    with (HERE/name).open('w', newline='') as out:
        writer = csv.DictWriter(out, fieldnames=list(rows[0]), delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


if __name__ == '__main__':
    source = (BOOK/'readings.js').read_bytes()
    print('readings.js SHA-256', hashlib.sha256(source).hexdigest())
    data = json.loads(source.decode().strip().removeprefix('const manuscript=').removesuffix(';'))
    rows = list(pairs(data['pages']))
    write('pairs.tsv', rows)
    write('exceptions.tsv', [r for r in rows if r['outcome'] != 'close'])
    write('counts.tsv', list(summary(rows)))

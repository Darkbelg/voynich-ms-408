"""Reproduce the comparison of the eleven high links in the original visual index."""
import csv
import hashlib
import sys
from make_queue import BOOK, GUIDE, HERE, edition, page_rows

sys.path.insert(0, str(GUIDE))
from plates import sheet, sources


def links():
    for page in edition()['pages']:
        scan = page['scan']
        for ink, _, group, _, angle, l, t, r, b, feature in page_rows(scan):
            if group == 'High link' and feature:
                assert not angle
                yield dict(ink=ink, code=f'Scan {scan:03}', scan=scan,
                           left=l, top=t, right=r, bottom=b)


def wide_returns():
    # Two distinct structures in the wider key. Include the two other
    # returns on the first line of f90r and a nearby example on scan 178.
    for ink in (165001001, 178001001, 165001005, 165001008, 178016027, 178016023):
        scan = ink // 1000000
        mark = next(m for m in page_rows(scan) if m[0] == ink)
        l, t, r, b = mark[5:9]
        yield dict(ink=ink, code=f'Scan {scan:03}', scan=scan,
                   left=l, top=t, right=r, bottom=b)


if __name__ == '__main__':
    rows = list(links())
    returns = list(wide_returns())
    with (HERE / 'links.tsv').open() as f:
        notes = list(csv.DictReader(f, delimiter='\t'))
    assert [str(r['ink']) for r in rows] == [n['ink'] for n in notes]
    for scan in {r['scan'] for r in rows + returns}:
        src = sources[scan]
        with (BOOK.parents[1] / src['file']).open('rb') as f:
            assert hashlib.file_digest(f, 'sha256').hexdigest() == src['sha256']
    # Preserve the indexed width and centre, leaving room below the two feet.
    panels = [dict(r, top=r['top']-48, bottom=r['bottom']+48) for r in rows]
    sheet(panels, HERE / 'links.png', across=2, width=575, height=316, zoom=2.2)
    sheet(returns, HERE / 'wide.png', across=2, width=606, height=359, zoom=1.6)
    print(f'Checked {len(rows)} links in the index and their original colour photographs.')

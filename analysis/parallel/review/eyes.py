"""Recheck the f46r slant boundaries and reproduce the comparison photographs."""
import argparse
import hashlib
import sys

from compare import compare
from make_queue import BOOK, GUIDE, HERE, page_rows, read, save

sys.path.insert(0, str(GUIDE))
from plates import sheet, sources

FOLDER = HERE / 'controls/eyes'
ROWS = [
    [91006059, 91009055, 91012038, 91014043],
    [13010004, 13011009, 14014012, 14023012],
    [13011013, 91014033, 91014037, 91014042],
    [91001041, 91004030, 91007023, 91010005],
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    panels = {}
    ids = [ink for row in ROWS for ink in row]
    for scan in (13, 14, 81, 84, 86, 87, 91):
        source = sources[scan]
        with (BOOK.parents[1] / source['file']).open('rb') as f:
            assert hashlib.file_digest(f, 'sha256').hexdigest() == source['sha256']
        for ink, _, _, _, _, l, t, r, b, _ in page_rows(scan):
            if ink in ids:
                panels[ink] = dict(file=source['file'], ink=ink, left=l, top=t, right=r, bottom=b)
    loc = list(read(FOLDER / 'locations.tsv'))
    assert len(set(ids)) == len(ids) == len(loc)
    assert loc == [{k: str(v) for k, v in p.items()} for p in panels.values()]
    if args.write:
        views = [dict(panels[i], scan=i // 1000000, code=sources[i // 1000000]['yale_label'])
                 for i in ids]
        sheet(views, FOLDER / 'eyes.png', across=4, width=286, height=213, zoom=2.65)
        context = [dict(scan=n, code=sources[n]['yale_label'], ink=f'{x}, {y}',
                        left=x-8, top=y-8, right=x+8, bottom=y+8)
                   for n, x, y in ((81, 1260, 390), (84, 1170, 475),
                                   (86, 2500, 3460), (87, 320, 3435))]
        sheet(context, HERE / 'surroundings.png', across=2, width=644, height=540, zoom=1.05)
    key = [dict(ink=p['ink'], role='recheck') for p in loc]
    results = list(compare(key, FOLDER))
    path = FOLDER / 'compare.tsv'
    if args.write:
        save(path, results)
    assert list(read(path)) == results
    print(len(results), 'pairs verified')


if __name__ == '__main__':
    main()


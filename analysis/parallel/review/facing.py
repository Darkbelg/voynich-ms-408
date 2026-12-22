"""Reproduce the two f31v comparisons using the Yale colour photographs."""
import hashlib
import sys

from make_queue import BOOK, GUIDE, HERE, edition, page_rows, save

sys.path.insert(0, str(GUIDE))
from plates import sheet, sources

CENTRES = [(62, 1400, 270), (63, 1410, 270), (62, 2660, 1298), (63, 77, 1297)]
BOWLS = [
    62002006, 62002018, 62002036, 62004025, 62004031, 62010013,
    62002004, 62002010, 62002014, 62002021, 62002025, 62002029,
    62002003, 62002008, 62002012, 62002013, 62002017, 62002023,
    62001004, 62001034, 62001043, 62001046, 62004023, 62004029,
]


def main():
    for scan in (62, 63):
        source = sources[scan]
        with (BOOK.parents[1] / source['file']).open('rb') as f:
            assert hashlib.file_digest(f, 'sha256').hexdigest() == source['sha256']
    facing = [dict(scan=s, left=x-8, top=y-8, right=x+8, bottom=y+8,
                   code=sources[s]['yale_label'], ink=f'{x}, {y}') for s, x, y in CENTRES]
    sheet(facing, HERE / 'facing.png', across=2, width=480, height=306, zoom=1.30)
    codes = edition()['codes']
    panels = {i:dict(scan=62, ink=i, left=l, top=t, right=r, bottom=b,
                     code=codes.get(group, '?'))
              for i, _, group, _, _, l, t, r, b, _ in page_rows(62) if i in BOWLS}
    ordered = [panels[i] for i in BOWLS]
    save(HERE / 'bowls.tsv', ordered)
    sheet(ordered, HERE / 'bowls.png', across=6, width=212, height=143, zoom=3.8)


if __name__ == '__main__':
    main()

"""Reproduce the curve, boundary and wider-key comparisons from the colour scans."""
import hashlib
import sys

from make_queue import BOOK, GUIDE, HERE, page_rows, read, save

sys.path.insert(0, str(GUIDE))
from plates import sheet, sources

CURVES = HERE / 'controls/curves'
FAMILIES = [
    # Reach of the upper arm, then the lower curl and direction of the foot.
    44008001, 44017001, 44022001, 47017001,
    7018001, 20018001, 17034001, 29004001,
    44001003, 44002001, 38006016, 40005020,
    47011001, 51012001, 38010018, 43012003,
]
DETAILS = [
    48001036, 153015006, 49002001, 102004001,
    49007011, 106013006, 48001035, 140104001,
    38013019, 38013020, 40002018, 40002019,
    47011011, 47015011, 48006010, 50007007,
]
TAILS = [
    38001021, 40001037, 41002033, 41004026,
    49001033, 52008018, 52002053, 52001047,
    52004022, 52009010, 52006041, 54003014,
]
BARS = [
    52003020, 52004031, 52004043, 56008001,
    52004004, 52007009, 54001011, 53009010,
    58001024, 58017001, 59001032, 59002030,
]
STEPS = [71001004, 48001036, 153015006, 27008005]
POSITION = [71008001, 74950003, 73903002, 73903003]


def main():
    locations = list(read(CURVES / 'locations.tsv'))
    ids = [r['ink'] for r in locations]
    assert len(set(ids)) == len(ids) == 27 and '44002001' not in ids
    for who in ('1', '2'):
        raw = list(read(CURVES / f'{who}-raw.tsv'))
        assert [r['ink'] for r in raw] == ids and all(r['observation'].strip() for r in raw)
    needed = set(map(int, ids)) | set(FAMILIES + DETAILS + TAILS + BARS + STEPS + POSITION)
    panels = {}
    for scan in sorted({i // 1000000 for i in needed}):
        src = sources[scan]
        with (BOOK.parents[1] / src['file']).open('rb') as f:
            assert hashlib.file_digest(f, 'sha256').hexdigest() == src['sha256']
        for ink, _, group, _, angle, l, t, r, b, _ in page_rows(scan):
            if ink in needed:
                assert not angle
                panels[ink] = dict(file=src['file'], ink=ink, left=l, top=t, right=r,
                                   bottom=b, scan=scan, code=src['yale_label'], original=group)
    assert panels.keys() == needed
    for row in locations:
        assert all(str(panels[int(row['ink'])][k]) == value for k, value in row.items())
    save(HERE / 'comparisons.tsv', [panels[i] for i in sorted(needed)])
    sheet([panels[i] for i in FAMILIES], CURVES / 'examples.png',
          across=4, width=292, height=179, zoom=2.8)
    sheet([panels[i] for i in DETAILS], HERE / 'comparisons.png',
          across=2, width=454, height=207, zoom=3.0)
    sheet([panels[i] for i in TAILS], HERE / 'tails.png',
          across=4, width=310, height=218, zoom=2.52)
    sheet([panels[i] for i in BARS], HERE / 'bars.png',
          across=4, width=312, height=258, zoom=2.0)
    sheet([panels[i] for i in STEPS], HERE / 'steps.png',
          across=2, width=494, height=335, zoom=1.66)
    sheet([panels[i] for i in POSITION], HERE / 'position.png',
          across=2, width=494, height=260, zoom=1.28)
    print('Verified both curve descriptions and', len(panels), 'indexed locations.')


if __name__ == '__main__':
    main()

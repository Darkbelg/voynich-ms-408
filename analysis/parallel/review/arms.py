"""Compare the first indexed marks and unusually wide boxes on scans 035–042."""
import hashlib
import sys
from make_queue import BOOK, GUIDE, HERE, page_rows

sys.path.insert(0, str(GUIDE))
from plates import sheet, sources


def panels():
    for scan in range(35, 43):
        src = sources[scan]
        with (BOOK.parents[1] / src['file']).open('rb') as f:
            assert hashlib.file_digest(f, 'sha256').hexdigest() == src['sha256']
        rows = [r for r in page_rows(scan) if r[6] > 300 and not r[9]]
        first = min(rows, key=lambda row: (row[1], row[0]))
        for row in rows:
            ink, _, _, _, angle, l, t, r, b, _ = row
            if row == first or r-l > 146:
                assert not angle
                yield dict(ink=ink, code=src['yale_label'], scan=scan,
                           left=l, top=t, right=r, bottom=b)


if __name__ == '__main__':
    rows = list(panels())
    sheet(rows, HERE / 'arms.png', across=3, width=470, height=296, zoom=2.3)
    for row in rows:
        print(*row.values())

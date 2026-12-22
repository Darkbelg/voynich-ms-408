"""Compare marks on the rims of the diagrams with shapes inside writing."""
import argparse
import csv
from hashlib import file_digest

from make_queue import BOOK, HERE, VISUAL, page_rows, read
from ring_views import sheet

PANELS = [
    122039001, 122039005, 122039010,
    122044010, 122045001, 122050007,
    129020002, 130175001, 124012045,
]


def verify(write=False):
    with (VISUAL.parent / 'corpus/sources.csv').open() as f:
        sources = {int(r['order']): r for r in csv.DictReader(f)}
    by_id = {}
    for scan in sorted({i // 1000000 for i in PANELS}):
        source = sources[scan]
        photo = BOOK.parents[1] / source['file']
        with photo.open('rb') as f:
            assert file_digest(f, 'sha256').hexdigest() == source['sha256']
        for i, _, _, _, angle, l, t, r, b, _ in page_rows(scan):
            if i in PANELS:
                by_id[i] = dict(ink=i, angle=angle, left=l, top=t, right=r,
                                bottom=b, source=photo)
    frames = {int(r['ink']) for r in read(HERE / 'open.tsv')
              if r['condition'] == 'Diagram feature'}
    paired = sorted(i for i in frames if i // 1000000 == 122)
    assert [i // 1000 for i in paired] == [n for n in range(122039, 122051) for _ in range(2)]
    assert set(PANELS) - {122039005, 124012045} <= frames
    assert {130000001 + n * 1000 for n in range(171, 176)} <= frames
    assert any(r['ink'] == '124012045' and r['reading'] == 'G18'
               for r in read(HERE / 'decisions.tsv'))
    records = [by_id[i] for i in PANELS]
    if write:
        sheet(None, records, HERE / 'frames.jpg', zoom=1.36)
    print('Checked 12 pairs of frame ends, the two square designs and the open G18.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    verify(parser.parse_args().write)

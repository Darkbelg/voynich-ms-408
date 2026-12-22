"""Verify the additional f57v and f66r comparison and rebuild its plates."""
import argparse
from hashlib import file_digest
from random import Random

from make_queue import BOOK, HERE, VISUAL, page_rows, read
from ring_views import sheet

FOLDER = HERE / 'controls/forks'
PANEL = [
    114017005, 114017006, 114002003,
    114021005, 114021006, 114013011,
    114024005, 114025001, 114039006,
    114027005, 114027006, 114044002,
]
OTHER = [
    114002001, 114003001, 114011007,
    114039009, 114040002, 114035001,
    114043001, 114049007, 114040003,
    114016004, 114020004, 114023004,
    114026005, 114037004, 114044005,
    114019003, 114026001, 114041004,
]
COLUMN = [119060001, 119071001, 119074001, 119075001, 119078001, 119083001]


def verify(write=False):
    import csv
    with (VISUAL.parent / 'corpus/sources.csv').open() as f:
        sources = {int(r['order']): r for r in csv.DictReader(f)}
    locations = list(read(FOLDER / 'locations.tsv'))
    by_ink = {int(r['ink']): r for r in locations}
    ids = sorted(PANEL + OTHER + COLUMN)
    Random(408).shuffle(ids)
    assert len(set(ids)) == 36 and list(by_ink) == ids and len(locations) == 36
    for who in ('1', '2'):
        records = list(read(FOLDER / (who + '.tsv')))
        assert [int(r['ink']) for r in records] == ids
        assert all(r['observation'].strip() and r['shape'].strip() for r in records)
    for scan, plates in [(114, [('peaks', PANEL), ('comparisons', OTHER)]),
                         (119, [('column', COLUMN)])]:
        source = sources[scan]
        path = BOOK.parents[1] / source['file']
        with path.open('rb') as f:
            assert file_digest(f, 'sha256').hexdigest() == source['sha256']
        marks = {r[0]: r for r in page_rows(scan)}
        for name, sequence in plates:
            panels = []
            for i in sequence:
                loc = by_ink[i]
                assert loc['file'] == source['file']
                assert [int(loc[k]) for k in ('left','top','right','bottom')] == marks[i][5:9]
                panels.append(dict(loc, angle=marks[i][4]))
            if write:
                sheet(path, panels, FOLDER / (name + '.jpg'), zoom=1.85 if scan == 114 else 2.4)
    print('Checked 36 comparison locations and both readers on f57v and f66r')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    verify(parser.parse_args().write)

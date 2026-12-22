"""Compare projecting feet with similarly tall examples on f75r–f78r."""
import argparse
import csv
from hashlib import file_digest
from random import Random

from make_queue import BOOK, HERE, VISUAL, page_rows, read
from ring_views import sheet

FOLDER = HERE / 'controls/descents'
RECHECK = [52006029, 92006045, 115040002, 135066015, 136006007, 139037033, 141045017]
SMALLER = [136055006, 139009029, 141003013, 136006007, 139037033, 141045017,
           135006001, 137025020, 138001036]
FIELDS = ('file','ink','left','top','right','bottom')


def selection():
    with (VISUAL.parent / 'corpus/sources.csv').open() as f:
        sources = {int(r['order']): r for r in csv.DictReader(f)}
    others, tall, marks = [], [], {}
    for scan in [52, 92, 115, *range(135, 142)]:
        rows = page_rows(scan)
        src = sources[scan]
        with (BOOK.parents[1] / src['file']).open('rb') as f:
            assert file_digest(f, 'sha256').hexdigest() == src['sha256']
        for i, _, group, _, angle, l, t, r, b, _ in rows:
            marks[i] = dict(zip(FIELDS, [src['file'], i, l, t, r, b]), angle=angle)
        if scan < 135:
            continue
        def largest(group, count):
            candidates = [(row[8]-row[6],row[0]) for row in rows
                          if row[2] == group and abs(row[4]) < 10]
            return [i for _, i in sorted(candidates, reverse=True)[:count]]
        tall.extend(largest('Group 63', 3))
        if scan in (135, 136, 139, 141):
            for label in ('Group 7', 'Group 30001014'):
                others.extend(largest(label, 1))
    ids = RECHECK + tall + others
    assert len(set(ids)) == len(ids) == 36
    return marks, ids


def verify(write=False):
    marks, ids = selection()
    shuffled = sorted(ids)
    Random(408).shuffle(shuffled)
    locs = list(read(FOLDER / 'locations.tsv'))
    assert locs == [{k:str(marks[i][k]) for k in FIELDS} for i in shuffled]
    for who in ('1', '2'):
        records = list(read(FOLDER / (who + '.tsv')))
        assert [int(r['ink']) for r in records] == shuffled
        assert all(r['observation'].strip() and r['shape'].strip() for r in records)
    tagged = {int(r['ink']) for r in read(HERE / 'decisions.tsv') if r['reading'] == 'G63a'}
    assert tagged.intersection(ids) == set(RECHECK[-3:])
    for i in SMALLER[:3] + SMALLER[6:]:
        r = next(r for r in page_rows(i // 1000000) if r[0] == i)
        assert r[2] == 'Group 7' and 45 <= r[8]-r[6] <= 100 and r[7]-r[5] < 88
    if write:
        plates(marks, ids)
    print('Checked 36 comparison locations and both readers for the projecting feet.')


def plates(marks, ids):
    for index, group in enumerate([ids[:12], ids[12:24], ids[24:], SMALLER]):
        records = [dict(marks[i], source=BOOK.parents[1] / marks[i]['file'])
                   for i in group]
        sheet(None, records, FOLDER / f'plate-{index+1}.jpg', zoom=2.3)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    verify(parser.parse_args().write)


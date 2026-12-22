"""Reproduce the separate G57 and G87 control check on f18r through f21v."""
import argparse
from collections import Counter
import csv
import hashlib
import random
import sys

from compare import compare
from make_queue import BOOK, FIELDS, GUIDE, HERE, VISUAL, edition, page_rows, read, save


FOLDER = HERE / 'controls/feet'


def selection():
    book = edition()
    skip = {int(row['ink']) for name in ('f18r-19r', 'f19v-20v', 'f21r-21v')
            for row in read(HERE / name / 'locations.tsv')}
    rng = random.Random(408)
    for scan in range(35, 43):
        source = book['pages'][scan - 1]['source']
        available = [row for row in page_rows(scan)
                     if row[0] not in skip and not row[4] and not row[9] and row[3] != '?']
        # Keep the second-stage G8 example and its surroundings off the list.
        if scan == 36:
            available = [r for r in available if r[7] < 2460 or r[5] > 2565
                         or r[8] < 770 or r[6] > 870]
        selected = []
        for group, n in [('G57', 2), ('G87', 2), ('G296', 1), ('G75', 1)]:
            pool = [r for r in available if book['codes'].get(r[2]) == group]
            selected.extend(rng.sample(pool, n))
        for r in sorted(selected, key=lambda x: (x[1], x[0])):
            yield (dict(zip(FIELDS, [source, r[0], *r[5:9]])),
                   dict(scan=scan, run=r[1], ink=r[0], role='control', previous=book['codes'][r[2]]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prepare', action='store_true')
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    loc, key = zip(*selection())
    if args.prepare:
        FOLDER.mkdir(parents=True, exist_ok=False)
        save(FOLDER / 'locations.tsv', loc)
        save(FOLDER / 'private.tsv', key)
        return
    for name, rows in [('locations', loc), ('private', key)]:
        assert list(read(FOLDER / f'{name}.tsv')) == [{k: str(v) for k, v in r.items()} for r in rows]
    with (VISUAL.parent / 'corpus/sources.csv').open() as f:
        sources = {r['file']: r for r in csv.DictReader(f)}
    for filename in {row['file'] for row in loc}:
        with (BOOK.parents[1] / filename).open('rb') as f:
            assert hashlib.file_digest(f, 'sha256').hexdigest() == sources[filename]['sha256']
    rows = list(compare(list(read(FOLDER / 'private.tsv')), FOLDER))
    path = FOLDER / 'compare.tsv'
    if args.write:
        save(path, rows)
        sys.path.insert(0, str(GUIDE))
        from plates import sheet
        panels = [dict(position, scan=r['scan'], code=r['previous'])
                  for position, r in zip(loc, rows) if r['previous'] in ('G57', 'G87')]
        sheet(sorted(panels, key=lambda r: (r['scan'], r['code'])),
              FOLDER / 'pairs.png', across=4, width=260, height=135, zoom=2.65)
    assert list(read(path)) == [{k: str(v) for k, v in r.items()} for r in rows]
    print(Counter((r['previous'], r['both_match_prior']) for r in rows))
    for row in rows:
        if not row['both_match_prior']:
            print(row['ink'], row['previous'], row['reader1'], row['reader2'])


if __name__ == '__main__':
    main()

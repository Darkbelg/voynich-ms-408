"""Replay the pilot selection, verify originals and compare the preserved reader files."""
import argparse
import csv
import hashlib
from pathlib import Path
import random
import sys
from collections import Counter

PILOT = Path(__file__).resolve().parent
sys.path.insert(0, str(PILOT.parent))
from compare import compare
from make_queue import BOOK, FIELDS, GUIDE, VISUAL, edition, page_rows, read, save

ROOT = BOOK.parents[1]
CONTROLS = {4: 12, 5: 4, 6: 4}


def selection(book, scan):
    # All pre-pilot question marks on these three scans were held aside.
    rows = page_rows(scan)
    targets = [r for r in rows if r[2:4] == ['Held aside', '?']]
    assert len(targets) == {4: 19, 5: 5, 6: 5}[scan]
    runs = {r[1] for r in targets}
    pool = [r for r in rows if r[1] in runs and r[3] != '?' and not r[9]]
    controls = random.Random(408 + scan).sample(pool, CONTROLS[scan])
    for row in sorted(targets + controls, key=lambda x: (x[1], x[0])):
        ink, run, group, token = row[:4]
        yield dict(scan=str(scan), run=str(run), ink=str(ink), role='target' if token == '?' else 'control',
                   previous='?' if token == '?' else book['codes'][group],
                   **dict(zip(FIELDS[2:], map(str, row[5:9]))))


def verify(args):
    with (VISUAL.parent / 'corpus/sources.csv').open() as f:
        sources = {r['order']: r for r in csv.DictReader(f)}
    for n in CONTROLS:
        src = sources[str(n)]
        assert hashlib.sha256((ROOT / src['file']).read_bytes()).hexdigest() == src['sha256']
    if args.guide:
        for line in (PILOT / 'guide.sha256').read_text().splitlines():
            digest, name = line.split('  ')
            assert hashlib.sha256((PILOT / name).read_bytes()).hexdigest() == digest, name
        assert not {int(r['scan']) for r in read(GUIDE / 'examples.tsv')} & CONTROLS.keys()
    book = edition()
    results = []
    for prefix, scans in [('a', [4]), ('b', [5, 6])]:
        key = [r for scan in scans for r in selection(book, scan)]
        locations = [{'file': sources[r['scan']]['file'], **{f: r[f] for f in FIELDS[1:]}} for r in key]
        assert locations == list(read(PILOT / f'{prefix}.tsv'))
        results.extend(dict(packet=prefix, **r) for r in compare(key, PILOT, prefix))
    table = PILOT / 'compare.tsv'
    if args.write:
        save(table, results)
    assert list(read(table)) == [{k: str(v) for k, v in r.items()} for r in results]
    targets = [r for r in results if r['role'] == 'target']
    controls = [r for r in results if r['role'] == 'control']
    assert Counter(r['outcome'] for r in targets) == {
        'firm match': 4, 'tentative match': 10, 'different': 3, 'both open': 12}
    assert Counter(r['outcome'] for r in controls) == {
        'firm match': 16, 'tentative match': 3, 'different': 1}
    assert [r['ink'] for r in controls if not r['both_match_prior']] == ['790']
    accepted = {r['ink']: r['reading'] for r in read(PILOT.parent / 'decisions.tsv') if r['batch'] == 'pilot'}
    assert accepted == {r['ink']: r['reader1'] for r in targets if r['outcome'] == 'firm match'}
    for ink, code in accepted.items():
        page = next(p for p in book['pages'] if p['scan'] == 4)
        assert book['codes'][page['localGroups'][ink]] == code == 'G296'
    if args.plate:
        sys.path.insert(0, str(GUIDE))
        from plates import sheet
        by_id = {r['ink']: r for r in results}
        panels = [('793', 'G296'), ('923', 'G296'), ('957', 'G296'), ('1043', 'G296'),
                  ('790', 'Shared bar?'), ('5029003', 'Detached arch')]
        sheet([dict(by_id[i], code=label) for i, label in panels], PILOT / 'comparison.png',
              across=3, width=278, height=170, zoom=2.5)
    print('Verified 3 Yale originals, 49 positions, 98 observations, 98 readings and 4 published decisions.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='Recreate compare.tsv')
    parser.add_argument('--plate', action='store_true', help='Recreate the comparison sheet with libvips')
    parser.add_argument('--guide', action='store_true', help='Verify the pilot version of the guide')
    verify(parser.parse_args())

"""Reconcile visible question marks with the leaf register. No shape recognition."""
import argparse
import csv
import json
import random
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOOK = HERE.parent
VISUAL = BOOK.parent / 'dictionary/10-review/visual'
GUIDE = VISUAL / 'reader-guide'
FIELDS = ['file', 'ink', 'left', 'top', 'right', 'bottom']


def read(path):
    with path.open() as f:
        yield from csv.DictReader(f, delimiter='\t')


def save(path, records):
    with path.open('w') as f:
        out = csv.DictWriter(f, fieldnames=list(records[0]), delimiter='\t', lineterminator='\n')
        out.writeheader()
        out.writerows(records)


def edition():
    return json.loads((BOOK / 'book.js').read_text().removeprefix('const book=').removesuffix(';\n'))


def page_rows(scan):
    data = (BOOK / f'data/{scan:03}.js').read_text()
    return json.loads(data.removeprefix(f'receive({scan},').removesuffix(');\n'))


def replacements(page):
    # The viewer hides aliases and renders local readings, digits and expanded parts.
    return ({int(i) for field in ('localGroups', 'local13', 'raisedReturn', 'details', 'separate')
             for i in page.get(field, {})} | set(page.get('folio', {}).get('ids', [])) |
            {b for field in ('shared', 'joined') for a, b in page.get(field, [])})


def inventory(book):
    runs = {int(r['word']): r for r in read(VISUAL / 'symbols/words.tsv')}
    kinds = {r['group']: r['kind'] for r in read(VISUAL / 'symbols/key.tsv')}
    reviewed = {int(r['ink']): path.parent.name for path in sorted(HERE.glob('*/compare.tsv'))
                for r in read(path) if r['role'] == 'target'}
    result = []
    for page in book['pages']:
        scan = page['scan']
        aliases = {b for field in ('joined', 'shared') for a, b in page.get(field, [])}
        rows = [r for r in page_rows(scan) if r[0] not in aliases]
        visible = {r[0] for r in rows}
        tentative = set(page.get('tentative', []))
        tentative.update(int(i) for i, parts in page.get('details', {}).items() if any(p[1] for p in parts))
        replaced = replacements(page)
        questions = [r for r in rows if r[3] == '?' and r[2] != 'Group 13' and r[0] not in replaced]
        counts = Counter(r[1] for r in questions)
        for ink, run, group, token, angle, l, t, r, b, feature in questions:
            w = runs.get(run, {})
            if not w:
                kind = 'outside register'
            elif feature:
                kind = 'feature'
            elif group == 'Held aside':
                kind = 'held'
            else:
                kind = kinds[group]
            members = set(map(int, w.get('ink', '').split()))
            first = (kind == 'held' and w['status'] == 'unresolved sign' and counts[run] == 1
                     and ink in members and len(members) > 1 and members <= visible
                     and not members & tentative and not w['features'] and not w['span']
                     and 'possible' not in w['before'] + w['after'])
            prior = reviewed.get(ink, '')
            condition = 'Pending decision' if prior else 'Unreviewed'
            if str(ink) in page.get('openReview', {}):
                condition = page['openReview'][str(ink)][0]
                assert prior, f'No independent comparison for {ink}'
            elif str(ink) in page.get('inkNotes', {}):
                prior = prior or page['label']
                condition = page['inkNotes'][str(ink)]
                assert condition in ('Unreadable', 'Unclassified', 'Partly unreadable')
            result.append(dict(scan=scan, folio=page['label'], segment=w.get('segment', ''), run=run,
                               ink=ink, kind=kind, first_pass=int(first), reviewed=prior, condition=condition,
                               questions=counts[run], status=w.get('status', ''), before=w.get('before', ''),
                               after=w.get('after', ''), original=group, left=l, top=t, right=r, bottom=b,
                               rotation=angle))
    assert len({r['ink'] for r in result}) == len(result)
    return result


def sample_page(book, batch, scan, n):
    page = next(p for p in book['pages'] if p['scan'] == scan)
    selected = [r for r in batch if r['scan'] == scan]
    if not selected or n < 0:
        raise SystemExit('Choose a scan with outstanding locations and a nonnegative control count.')
    if any(int(r['scan']) == scan for r in read(GUIDE / 'examples.tsv')):
        print('This scan occurs in the guide. Check for overlap and remove revealing examples before stage two.')
    targets = {r['ink'] for r in selected}
    runs = {r['run'] for r in selected}
    rows = page_rows(scan)
    skip = replacements(page)
    # Replay the original control pool when a later boundary correction
    # included an already labelled neighbour in a target's outline.
    skip.difference_update(b for a, b in page.get('joined', []) if a in targets)
    pool = [r for r in rows if r[1] in runs and r[3] != '?' and not r[9] and r[0] not in skip]
    if not n and pool:
        raise SystemExit(f'Scan {scan} has {len(pool)} eligible controls. Include some in the packet.')
    if n > len(pool):
        raise SystemExit(f'Only {len(pool)} eligible controls on this scan.')
    controls = random.Random(408 + scan).sample(pool, n)
    mixed = [r for r in rows if r[0] in targets] + controls
    packet, key = [], []
    for row in sorted(mixed, key=lambda x: (x[1], x[0])):
        ink, run, group = row[:3]
        packet.append(dict(zip(FIELDS, [page['source'], ink, *row[5:9]])))
        key.append(dict(scan=scan, run=run, ink=ink, role='target' if ink in targets else 'control',
                        previous='?' if ink in targets else book['codes'][group]))
    return packet, key, selected


def packet(book, batch, scans, controls, dst):
    if len(set(scans)) != len(scans) or len(scans) != len(controls):
        raise SystemExit('Supply one control count per scan, with no duplicate scans.')
    rows = [sample_page(book, batch, scan, n) for scan, n in zip(scans, controls)]
    dst.mkdir(parents=True, exist_ok=False)
    for i, filename in enumerate(('locations.tsv', 'private.tsv', 'selection.tsv')):
        save(dst / filename, [r for page in rows for r in page[i]])
    print(sum(len(p[2]) for p in rows), 'targets and', sum(controls), 'controls.',
          f'Share only {dst}/locations.tsv for stage one.')


def ring_number(page, row):
    """Use the same ownership rule as the visual book, including the shared corner."""
    x = (int(row['left']) + int(row['right'])) / 2
    y = (int(row['top']) + int(row['bottom'])) / 2
    return max(i for i, (l, t, r, b) in enumerate(page['rings'], 1)
               if l <= x < r and t <= y < b)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--packet', type=int, nargs='+', metavar='SCAN')
    parser.add_argument('--controls', type=int, nargs='+')
    parser.add_argument('--scope', choices=['first', 'all', 'other', 'margin'], default='first',
                        help='Other selects non-priority main lines, margin selects segments above 900.')
    parser.add_argument('--segments', nargs=2, type=int, metavar=('FROM', 'TO'),
                        help='Limit one scan to a continuous range of numbered segments, inclusive.')
    parser.add_argument('--ring', type=int, choices=range(1, 10),
                        help='Limit scan 158 to one ring as displayed in the book.')
    parser.add_argument('--out', type=Path, help='New directory for an independent batch')
    args = parser.parse_args()
    opts = [args.packet, args.controls, args.out]
    if any(x is not None for x in opts) and not all(x is not None for x in opts):
        parser.error('Supply --packet, --controls and --out together.')
    if args.segments and (len(args.packet or []) != 1 or args.segments[0] > args.segments[1]):
        parser.error('Choose one scan and an ascending segment range.')
    if args.ring and (args.packet != [158] or args.segments):
        parser.error('Choose scan 158 alone without a segment range to select a ring.')
    book = edition()
    records = inventory(book)
    first = [r for r in records if r['first_pass']]
    todo = [r for r in first if not r['reviewed']]
    print(len(records), 'questions in', len({r['run'] for r in records}), 'runs',
          dict(Counter(r['kind'] for r in records)))
    print(len(first), 'first-pass locations,', len(todo), 'awaiting review')
    print(dict(Counter(r['condition'] for r in records)))
    if args.packet is None:
        save(HERE / 'queue.tsv', records)
    else:
        if args.scope != 'first':
            todo = [r for r in records if not r['reviewed'] and (
                args.scope == 'all' or
                args.scope == 'other' and not r['first_pass'] and r['segment'] and int(r['segment']) <= 900 or
                args.scope == 'margin' and r['segment'] and int(r['segment']) > 900)]
        if args.segments:
            low, high = args.segments
            todo = [r for r in todo if r['segment'] and low <= int(r['segment']) <= high]
        if args.ring:
            page = next(pg for pg in book['pages'] if pg['scan'] == 158)
            todo = [r for r in todo if r['scan'] == 158 and ring_number(page, r) == args.ring]
        packet(book, todo, args.packet, args.controls, args.out)

"""Verify the frozen packets, decisions and current queue, then index damage."""
import argparse
from collections import Counter
import csv
import hashlib
import sys

from compare import compare
from make_queue import BOOK, GUIDE, HERE, VISUAL, edition, inventory, page_rows, read, sample_page


def strings(rows):
    return [{k: str(v) for k, v in r.items()} for r in rows]


def verify_batch(book, path, sources):
    folder = path.parent
    key = list(read(folder / 'private.tsv'))
    assert list(read(path)) == strings(compare(key, folder)), folder
    selected = list(read(folder / 'selection.tsv'))
    assert all(not r['reviewed'] and r.get('condition', 'Unreviewed') == 'Unreviewed'
               for r in selected)
    locations = []
    private = []
    for scan in dict.fromkeys(r['scan'] for r in selected):
        targets = [dict(scan=int(scan), run=int(r['run']), ink=int(r['ink']))
                   for r in selected if r['scan'] == scan]
        controls = sum(r['scan'] == scan and r['role'] == 'control' for r in key)
        packet, answer, _ = sample_page(book, targets, int(scan), controls)
        assert all(r['file'] == sources[scan]['file'] for r in packet)
        locations.extend(packet)
        private.extend(answer)
    assert strings(locations) == list(read(folder / 'locations.tsv')), folder
    assert strings(private) == key, folder
    by_id = {str(r['ink']): r for r in locations}
    assert sorted(r['ink'] for r in selected) == sorted(r['ink'] for r in key if r['role'] == 'target')
    for r in selected:
        assert all(r[k] == str(by_id[r['ink']][k]) for k in ('left', 'top', 'right', 'bottom'))
    return by_id


def damage_index(queue, book, sources):
    notes = {r['ink']: r['note'] for r in read(HERE / 'open.tsv')}
    for leaf in ('114v', '115r'):
        notes.update({r['ink']: r['note'] for r in read(BOOK / leaf / 'decisions.tsv')})
    lines = ['# Unreadable ink in the visual book', '',
             'These are reviewed locations. An unreviewed question mark says nothing about legibility. '
             'See the [full queue](queue.tsv) for visible shapes awaiting classification and other cases.', '',
             'Coordinates are x and y ranges in the original Yale colour photographs. '
             'Select a folio for the book or a TIFF for the original. '
             'The [source register](../../dictionary/10-review/corpus/sources.csv) records attribution, retrieval dates and checksums.', '']
    extra = []
    for page in book['pages']:
        for ink, note in page.get('inkNotes', {}).items():
            if note != 'Partly unreadable' or ink not in page.get('localGroups', {}):
                continue
            scan = page['scan']
            mark = next(r for r in page_rows(scan) if r[0] == int(ink))
            extra.append(dict(scan=str(scan), folio=page['label'], ink=ink,
                              **dict(zip(('left','top','right','bottom'), mark[5:9]))))
            code = book['codes'][page['localGroups'][ink]]
            notes[ink] = ('Tentative ' if int(ink) in page.get('tentative', []) else '') + code + '. ' + notes[ink]
    for category, explanation in [
            ('Unreadable', 'The surviving traces do not support a reliable outline.'),
            ('Partly unreadable', 'Some of the contour can be traced. A missing or obscured part still matters for classification.'),
            ('Partly unreadable with a displayed reading', 'These readings are outside the question-mark count.')]:
        rows = extra if category.endswith('reading') else [r for r in queue if r['condition'] == category]
        lines.extend([f'## {category} · {len(rows)}', '', explanation, '',
                      '| Folio | Ink | x · y | Observation | Source |',
                      '| --- | --- | --- | --- | --- |'])
        for r in rows:
            i, scan = r['ink'], r['scan']
            s = sources[scan]
            lines.append(f"| [{r['folio']}](../index.html#{scan}) | {i} | {r['left']}–{r['right']} · "
                         f"{r['top']}–{r['bottom']} | {notes[i]} | [TIFF](../../../{s['file']}) · "
                         f"[Yale]({s['yale_original_url']}) · [Record](../../dictionary/10-review/corpus/sources.csv#L{int(scan)+1}) |")
        lines.append('')
    return '\n'.join(lines)


def check_complete(book, queue, firm, separate):
    """Reconstruct the original questions independently of the current review packets."""
    initial = set()
    for page in book['pages']:
        scan = page['scan']
        ids = {str(i) for i, _, group, token, *_ in page_rows(scan)
               if token == '?' and group != 'Group 13'}
        ids.difference_update(map(str, page.get('folio', {}).get('ids', [])))
        # Two page editions preceded the pilot. Only the end of f115r
        # line 19 was reconsidered in this pass.
        if scan in (202, 203):
            for field in ('localGroups', 'local13', 'raisedReturn', 'details'):
                ids -= set(page.get(field, {})) - {'203019064'}
            ids.difference_update(str(b) for a, b in page.get('joined', []))
        assert initial.isdisjoint(ids)
        initial.update(ids)
    assert len(initial) == 7746
    labelled = {i for i, r in separate.items() if r['condition'] == 'Previously labelled'}
    assert labelled == {'206952002'} and initial.isdisjoint(labelled)
    outcomes = [r['ink'] for r in firm + queue] + list(separate.keys() - labelled)
    assert len(outcomes) == len(initial) and set(outcomes) == initial
    assert all(r['reviewed'] and r['condition'] not in ('Unreviewed', 'Pending decision')
               for r in queue), 'Unfinished decisions'
    print(len(initial), 'original questions checked by ID,', len(firm), 'classified,',
          len(separate) - len(labelled), 'set aside,', len(queue), 'assessed and still open')


def audit(args):
    with (VISUAL.parent / 'corpus/sources.csv').open() as f:
        sources = {r['order']: r for r in csv.DictReader(f)}
    book = edition()
    queue = list(read(HERE / 'queue.tsv'))
    assert strings(inventory(book)) == queue, 'Run review/make_queue.py first'
    # A comparison can be complete before its editorial pass starts. Require
    # every target in that packet to be pending and still visible in the book.
    pending = {(r['reviewed'], r['scan'], r['ink']) for r in queue
               if r['condition'] == 'Pending decision'}
    waiting = {name for name, _, _ in pending}
    open_rows = list(read(HERE / 'open.tsv'))
    firm = list(read(HERE / 'decisions.tsv'))
    visible = {r['ink']: r for r in queue}
    separate = {r['ink']: r for r in read(HERE / 'scope/locations.tsv')}
    assert not visible.keys() & separate.keys()
    assert {(p['scan'], i):v for p in book['pages'] for i,v in p.get('separate', {}).items()} == {
        (int(r['scan']), i): [r['category'], r['note']] for i,r in separate.items()}
    for r in open_rows:
        q = separate.get(r['ink']) or visible[r['ink']]
        assert (r['batch'], r['condition']) == (q['reviewed'], q['condition'])
    assert not any(r['ink'] in visible or r['ink'] in separate for r in firm)
    if args.complete:
        check_complete(book, queue, firm, separate)
    records, positions, scanned = [], {}, set()
    for path in sorted(HERE.glob('*/compare.tsv')):
        name = path.parent.name
        if name != 'pilot':  # the split pilot has a separate replay in pilot/check.py
            positions.update(verify_batch(book, path, sources))
        rows = list(read(path))
        targets = [r for r in rows if r['role'] == 'target']
        controls = [r for r in rows if r['role'] == 'control']
        records.extend((name, r['scan'], r['ink']) for r in targets)
        scanned.update(r['scan'] for r in rows)
        result = 'pending decision' if name in waiting else f"{sum(r['batch'] == name for r in firm)} published"
        print(name, len(targets), 'targets,', result + ',',
              sum(r['both_match_prior'] == '1' for r in controls), 'of', len(controls), 'controls matched by both')
    assert len({i for _, _, i in records}) == len(records), 'Repeated target'
    assert pending == {r for r in records if r[0] in waiting}, 'Partially decided packet'
    assert sorted(r for r in records if r[0] not in waiting) == sorted(
        (r['batch'], r['scan'], r['ink']) for r in open_rows + firm)
    print(len(separate), 'separate locations outside the question-mark queue')
    scanned.update(r['scan'] for r in separate.values())
    for scan in scanned:
        source = sources[scan]
        with (BOOK.parents[1] / source['file']).open('rb') as f:
            assert hashlib.file_digest(f, 'sha256').hexdigest() == source['sha256'], scan
    report = HERE / 'unreadable.md'
    contents = damage_index(queue, book, sources)
    if args.write:
        report.write_text(contents)
    assert report.read_text() == contents, 'Refresh with review/audit.py --write'
    if args.plate:
        sys.path.insert(0, str(GUIDE))
        from plates import sheet
        ids = ['604','595','10001016','14012006','17025009','19012001']
        labels = {r['ink']: r['reading'] for r in firm} | {r['ink']: r['condition'] for r in open_rows}
        panels = [dict(positions[i], scan=int(positions[i]['file'].split('/')[1].split('_')[0]),
                       code=labels[i].replace('+', ' + ')) for i in ids]
        sheet(panels, HERE / 'examples.png', across=3, width=328, height=202, zoom=2.8)
    print(len(scanned), 'originals checked,', len(records), 'targets including pilot,',
          len(queue), 'visible question marks,', len({r['run'] for r in queue}), 'runs')
    print(Counter(r['condition'] for r in queue))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='Refresh unreadable.md')
    parser.add_argument('--plate', action='store_true', help='Recreate examples.png')
    parser.add_argument('--complete', action='store_true', help='Require an outcome for all 7,746 original IDs')
    audit(parser.parse_args())

"""N8, first screen only. Keep the two development faces separate from all test writing."""
import argparse
import csv
import hashlib
import io
import json
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
PLAN = HERE.parent
A = PLAN.parent
BOOK = A / 'parallel'
TR = A / 'translation'
SCANS = ('175', '176')
VESSELS = ('V22', 'V26')


def rows(path):
    with path.open(encoding='utf-8', newline='') as stream:
        for row in csv.DictReader(stream, delimiter='\t'):
            if row['scan'] in SCANS:
                yield row


def emit(name, header, data, check):
    out = io.StringIO()
    writer = csv.writer(out, delimiter='\t', lineterminator='\n')
    writer.writerow(header.split())
    writer.writerows(data)
    path = HERE / name
    if check:
        if path.read_text() != out.getvalue():
            raise ValueError(f'Changed result or input in {name}')
    else:
        path.write_text(out.getvalue())


def edges():
    singles = [r for r in rows(PLAN/'roster.tsv') if r['role']=='fit' and r['picture_count']=='1']
    assert tuple(r['vessel'] for r in singles) == VESSELS
    excluded = {w for r in rows(TR/'labels/queries.tsv') for w in r['words'].split()}
    excluded.update(r['run'] for r in rows(TR/'vessels/inscriptions.tsv'))
    by_word = defaultdict(list)
    data = subprocess.check_output(['node', BOOK/'inventory.cjs', '--mode', 'forms', *SCANS])
    for m in map(json.loads, data.splitlines()):
        by_word[str(m['word'])].append(m)

    for vessel in singles:
        v = vessel['vessel']
        lines = [r for r in rows(TR/'paired_labels/blocks.tsv') if r['vessel']==v]
        assert [int(r['line']) for r in lines] == list(range(int(vessel['first_line']), int(vessel['last_line'])+1))
        block = {}
        for line in lines:
            for word in line['words'].split():
                if word in excluded:
                    continue
                assert by_word[word]
                for mark in by_word[word]:
                    assert mark['scan']==int(vessel['scan']) and mark['line'] in (None, int(line['line']))
                    # The book emits a join once with aliases, a split several times with the same id.
                    block.setdefault(mark['id'], []).append(mark)
        locations = list(block.values())
        print(v, len(locations), 'physical locations')
        for side, window in [('start', locations[:6]), ('end', locations[-6:])]:
            assert len(window)==6
            yield (v, side), window


def result(pair):
    for window in pair:
        marks = [m for location in window for m in location]
        if any(m['status']!='form' or m['tentative'] or m['line'] is None for m in marks):
            return 'missing', ''
        if len({m['line'] for m in marks}) != 1:
            return 'missing', ''
    def signature(location):
        return [(m['code'], m['variant'], m['slants'], m.get('returnVariant'), m.get('contact'))
                for m in location]
    differences = [i for i, (a,b) in enumerate(zip(*pair), 1) if signature(a) != signature(b)]
    return ('different' if differences else 'same'), ' '.join(map(str, differences))


def main(check):
    paths = [PLAN/'protocol.md', PLAN/'roster.tsv', TR/'paired_labels/blocks.tsv',
             TR/'paired_labels/mapping.tsv', TR/'labels/queries.tsv', TR/'vessels/inscriptions.tsv']
    paths.extend(BOOK/f for f in ('inventory.cjs', 'viewer.js', 'book.js', 'parts.js',
                                  'lines/map.js', 'lines/layout.js', 'data/175.js', 'data/176.js'))
    emit('inputs.tsv', 'repository_path sha256',
         [(p.relative_to(A.parent), hashlib.sha256(p.read_bytes()).hexdigest()) for p in paths], check)

    windows = dict(edges())
    targets, details = [], []
    for (v,side), window in windows.items():
        right = None
        for location in window:
            left = min(m['box'][0] for m in location)
            gap = '' if right is None else left - right
            right = max(m['box'][2] for m in location)
            for m in location:
                targets.append([m['scan'], m['id'], *m['box']])
                details.append([v, side, m['word'], m['line'], m['id'], ' '.join(map(str,m['aliases'])),
                                m['part'], m['status'], int(m['tentative']), m['code'], m['variant'],
                                m['slants'], m.get('returnVariant'), m.get('contact'), gap,
                                m.get('note') or ' '.join(m.get('review', []))])
    emit('targets.tsv', 'scan ink left top right bottom', targets, check)
    emit('locations.tsv', 'vessel edge run line ink aliases part status tentative code variant slants '
         'return_variant contact gap_from_previous_box note', details, check)

    comparisons = []
    for side in ('start', 'end'):
        for offset in range(4):
            i = offset if side=='start' else 3-offset
            pair = [windows[v,side][i:i+3] for v in VESSELS]
            ink = [' '.join(str(location[0]['id']) for location in w) for w in pair]
            status, differing = result(pair)
            comparisons.append([side, offset, *ink, status, differing])
    emit('offsets.tsv', 'edge offset V22_ink V26_ink inventory_result differing_positions', comparisons, check)
    counts = Counter(r[4] for r in comparisons)
    print(dict(counts))
    print('Stop. No shared triple.' if not counts['same'] else 'Review shared offsets before continuing.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    main(parser.parse_args().check)

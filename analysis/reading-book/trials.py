"""Publish editable, photograph-based trial divisions separately from the sign index."""
import csv
from collections import Counter
from io import StringIO
from pathlib import Path
from math import hypot

LAYOUT = Path(__file__).resolve().parent/'layout'


def records(path):
    with path.open() as f:
        yield from csv.DictReader(f, delimiter='\t')


def rows(field):
    return set() if field == '-' else set(map(int, field.split(',')))


def tsv(items):
    buf = StringIO()
    out = csv.DictWriter(buf, fieldnames=items[0], delimiter='\t', lineterminator='\n')
    out.writeheader()
    out.writerows(items)
    return buf.getvalue()


def gap(kind, a, b):
    """Classify the boundary after a, including across strip cuts on a ring."""
    if b is None:
        return ''
    if b[4]:
        return 'join'
    assert a[3] == b[2] and a[3].rstrip('^') in ('clear', 'possible')
    l,t,r,d = a[5][-1][5]
    x,y,u,v = b[5][0][5]
    distance = x-r if kind == 'line' else hypot(max(0, x-r, l-u), max(0, y-d, t-v))
    return 'wide' if distance > 150 else a[3].rstrip('^')


def publish(pages, *, capture=None):
    primary = {}
    for path in sorted(LAYOUT.glob('?.tsv')):
        for rec in records(path):
            scan = int(rec['scan'])
            assert scan not in primary and rec['evidence']
            primary[scan] = dict(rec, reader=path.stem)
    assert set(primary) == {p['scan'] for p in pages if p['lines']}
    second = {int(r['scan']): r for r in records(LAYOUT/'second.tsv')}
    assert len(second) == 18 and second.keys() <= primary.keys()
    decisions = list(records(LAYOUT/'review.tsv'))
    anchors, coverage = [], []
    for p in pages:
        scan = p['scan']
        # The earlier pilot remains a separate baseline for replication.
        pilot = p.get('stops', {})
        by_row = {n: rs for n,k,rs in p['lines'] if k != 'label'}
        assert len(by_row) == sum(k!='label' for _,k,_ in p['lines'])
        review = primary.get(scan)
        ends, unsure, notes = {}, set(), []
        if review:
            notes.append(review['evidence'])
            ends = {n: pilot.get(n,'layout') for n in rows(review['ends'])}
            unsure = rows(review['unsure'])
            assert pilot.keys() <= ends.keys() and not unsure.intersection(ends)
            if scan in second:
                other = second[scan]
                notes.append('Second reader · '+other['evidence'])
                unsure |= (rows(other['ends']) | rows(other['unsure'])) - ends.keys()
            assert (set(ends) | unsure) <= by_row.keys(), scan
        # Resolve selected disagreements and anchor endings that fall inside a book row.
        special = {}
        for rec in decisions:
            if int(rec['scan']) != scan:
                continue
            n, ink = int(rec['row']), int(rec['ink'])
            run, = [r for r in by_row[n] if r[5][-1][0] == ink]
            assert rec['decision'] in ('end','open')
            notes.append('Review · '+rec['basis'])
            if run is by_row[n][-1]:
                if rec['decision'] == 'end':
                    ends[n] = 'layout'
                    unsure.discard(n)
                else:
                    assert n not in ends
                    unsure.add(n)
            else:
                special[run[0]] = rec['decision']
        if review:
            p['layout'] = dict(notes=notes, reader=review['reader'], open=sorted(unsure))
        p['divisions'] = []
        counts = Counter()
        for n,kind,runs in p['lines']:
            for i,run in enumerate(runs):
                last = i == len(runs)-1
                following = runs[i+1] if not last else runs[0] if kind == 'ring' else None
                reason = gap(kind,run,following)
                check = special.get(run[0])
                if last and kind != 'label':
                    if n in ends:
                        reason,check = ends[n],'end'
                    elif n in unsure:
                        check = 'open'
                if check:
                    ink,_,_,part,_,box,*_ = run[5][-1]
                    if not last and check == 'end':
                        reason = 'inside'
                    anchors.append(dict(scan=scan,folio=p['label'],row=n,kind=kind,run=run[0],
                                        ink=ink,part=part,box=' '.join(map(str,box)),decision=check))
                p['divisions'].append(reason)
                counts[reason] += 1
        stops = sum(v for k,v in counts.items() if k not in ('','clear','possible','wide','join'))
        assert stops == len(ends) + list(special.values()).count('end')
        coverage.append(dict(scan=scan,folio=p['label'],rows=len(p['lines']),runs=len(p['divisions']),
                             clear=counts['clear'],doubtful=counts['possible'],joins=counts['join'],
                             wide=counts['wide'],ends=stops,open_ends=len(unsure)+list(special.values()).count('open'),
                             review=review['reader']+'.tsv' if review else 'no indexed writing',
                             photograph=p['source'],yale=p['yale']))
    assert {int(r['scan']) for r in decisions} <= primary.keys()
    # Do not silently relocate a reader decision after a new line or ink assignment.
    if capture is not None:
        with capture.open('x') as out:
            out.write(tsv(anchors))
    else:
        assert (LAYOUT/'anchors.tsv').read_text() == tsv(anchors), 'Recheck the changed layout anchors'
    print('Trial divisions', {k:sum(r[k] for r in coverage) for k in ('clear','doubtful','ends','open_ends','joins','wide')})
    return tsv(coverage)

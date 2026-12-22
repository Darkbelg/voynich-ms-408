"""Audit the reserve using only the two packet reports and saved TSV metadata."""
import csv
import json
from itertools import combinations
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
PACKETS = 'maple nettle oak pine quill rose sage thorn umber vine willow'.split()


def read(path):
    with path.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def traces(packet, reader, areas):
    """Locate anchors in each report before consulting any geometry or book counts."""
    path = BASE / packet / f'{reader}.tsv'
    groups = {a: [] for a in areas}
    for line, item in enumerate(read(path), 2):
        groups[item['area']].append((line, int(item['x']), item['reading']))
    for area, rows in groups.items():
        labels = [r[2].strip('[]') for r in rows]
        left = [i for i, g in enumerate(labels) if g in ('G3', 'G3a', 'G3b', 'G3u')]
        right = [i for i, g in enumerate(labels) if g == 'G64']
        assert len(left) == len(right) > 0
        start = 0
        for n, (i, j) in enumerate(zip(left, right, strict=True), 1):
            assert start + 2 == i < j and labels[start:i] == ['G1', 'G87']
            assert labels[j+1] == 'G75'
            middle = labels[i+1:j]
            cups = bool(middle) and all(g == 'G296' for g in middle)
            trace = rows[i:j+1]
            x3, x64 = rows[i][1], rows[j][1]
            full = rows[start:j+2]
            yield (area, n), dict(
                source=f'{path}#L{full[0][0]}-L{full[-1][0]}',
                report=' '.join(r[2] for r in full),
                trace=' '.join(r[2] for r in trace),
                x=' '.join(str(r[1]) for r in trace), left3=x3, left64=x64,
                interval=x64-x3, count=len(middle) if cups else '',
                firm_cups=int(cups and all(r[2] == 'G296' for r in trace[1:-1])),
                firm_trace=int(cups and all('[' not in r[2] for r in trace)),
                firm_frame=int(cups and all('[' not in r[2] for r in full)))
            start = j + 2
        assert start == len(rows)


def audit():
    reports = [{}, {}]
    for packet in PACKETS:
        areas = [a['area'] for a in read(BASE / packet / 'areas.tsv')]
        for r, dest in enumerate(reports, 1):
            dest.update(traces(packet, r, areas))
    assert reports[0].keys() == reports[1].keys()
    geometry = read(HERE / 'geometry-cases.tsv')
    # Rebuild the left-edge threshold from the non-reserve rows only.
    cut = sum(median(float(g['raw']) for g in geometry if g['fold'] != '0'
                     and g['k'] == k) for k in ('1', '2')) / 2
    print('Left-edge cutoff', cut)
    reserve = {g['ink']: g for g in geometry if g['fold'] == '0'}
    seen = set()
    for a in read(BASE / 'areas.tsv'):
        if (a['area'], 1) not in reports[0]:
            continue
        # The packet rectangles were cut from the book. Match by scan and
        # left-to-right order within each rectangle, never by the cup count.
        in_area = [reserve[ink] for ink in a['inks'].split() if ink in reserve]
        assert len(in_area) == sum(key[0] == a['area'] for key in reports[0])
        for n, g in enumerate(in_area, 1):
            key = a['area'], n
            seen.add(key)
            assert g['scan'] == a['scan'] and g['row'] == a['row']
            recs = json.loads(g['records'])
            box3, box64 = recs[2][0][-1], recs[-2][0][-1]
            row = {f:a[f] for f in ('area','scan','folio','row','rectangle','photo','yale')}
            row.update(ordinal=n, ink=g['ink'], last=recs[-1][0][0],
                       shaft=recs[2][0][0], loop=recs[-2][0][0],
                       book_left3=box3[0], book_left64=box64[0], shared=g['shared'],
                       book=int(g['k']), raw=float(g['raw']), raw_pred=int(g['raw_pred']),
                       shift=float(g['shift']), shift_pred=int(g['shift_pred']))
            assert row['raw'] == box64[0] - box3[0]
            assert row['raw_pred'] == 1 + (row['raw'] > cut)
            for i, report in enumerate(reports, 1):
                obs = report[key]
                row.update({f'r{i}_{k}':v for k,v in obs.items()})
                row[f'r{i}_pred'] = 1 + (obs['interval'] > cut)
            yield row
    assert seen == reports[0].keys()


def scores(rows):
    for flag in ('count', 'firm_cups', 'firm_trace', 'firm_frame'):
        usable = [x for x in rows if x[f'r1_{flag}'] and x[f'r2_{flag}']
                  and x['r1_count'] == x['r2_count']]
        print(flag, len(usable), 'doubles', sum(x['r1_count']==2 for x in usable))
        for name in ('book','raw_pred','shift_pred','r1_pred','r2_pred'):
            print(name, sum(x['r1_count']==x[name] for x in usable), 'misses',
                  [x['ink'] for x in usable if x['r1_count']!=x[name]])
        # Rank a double against a single on the same scan, keeping ties separate.
        for name in ('raw','shift','r1_interval','r2_interval'):
            diffs = [(x[name]-y[name])*(x['r1_count']-y['r1_count'])
                     for x,y in combinations(usable, 2)
                     if x['scan']==y['scan'] and x['r1_count']!=y['r1_count']]
            print(name, len(diffs), 'higher', sum(d>0 for d in diffs), 'ties', diffs.count(0))


if __name__ == '__main__':
    rows = list(audit())
    assert len({x['ink'] for x in rows}) == len(rows) == 62
    with (HERE / 'readers.tsv').open('w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    scores(rows)

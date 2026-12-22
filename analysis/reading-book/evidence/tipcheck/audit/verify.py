"""Reproduce the frozen tip check by exhaustive placement of labels within each scan."""

from collections import Counter, defaultdict
from csv import DictReader, DictWriter
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
from pathlib import Path
from statistics import median
import re

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
BATCHES = [f'early{i}' for i in range(5)] + [f'late{i}' for i in range(3)]
READERS = ('1', '2')
TIPS = {'G3a', 'G3b'}


def read(path):
    with path.open(encoding='utf-8', newline='') as f:
        return list(DictReader(f, delimiter='\t'))


def write(name, rows):
    with (HERE/name).open('w', encoding='utf-8', newline='') as f:
        writer = DictWriter(f, fieldnames=rows[0].keys(), delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def packet():
    sample = BASE/'sample.tsv'
    rows = read(sample)
    # Freeze identifiers, boxes and outcomes without using inherited tip readings.
    fields = ('batch', 'scan', 'ink', 'box', 'following', 'outcome')
    frozen = ['\t'.join(fields)] + ['\t'.join(r[k] for k in fields) for r in rows]
    digest = sha256(('\n'.join(frozen)+'\n').encode()).hexdigest()
    assert digest == '526dcb0d714ba7c84463f04b9e471a1f67840c9eabe7921d7759d65847bb26f2'
    assert len(rows) == len({r['ink'] for r in rows}) == 126
    assert {r['batch'] for r in rows} == set(BATCHES)
    margins = Counter((r['scan'], r['outcome']) for r in rows)
    assert len(margins) == 42 and set(margins.values()) == {3}
    for r in rows:
        r.pop('tip', None)
        assert r['outcome'] in ('G13', 'G75')
        assert r['left'] == 'G1' and r['continuous'] == '0' and r['scan'] not in ('135', '145')
        assert r['batch'].startswith('early' if int(r['scan']) < 159 else 'late')
    for batch in BATCHES:
        sites = [r for r in rows if r['batch'] == batch]
        locations = read(BASE/batch/'locations.tsv')
        assert [(r['ink'], r['box']) for r in sites] == [(r['ink'], r['box']) for r in locations], batch
        for reader in READERS:
            path = BASE/batch/f'{reader}.tsv'
            answers = read(path)
            assert [r['ink'] for r in sites] == [r['ink'] for r in answers], path
            for site, answer in zip(sites, answers):
                assert list(answer) == ['ink', 'reading', 'next', 'gap', 'observation'], path
                assert all(answer.values()) and re.fullmatch(r'[0-9]+|\?', answer['gap']), (path, site['ink'])
                for field in ('reading', 'next', 'gap'):
                    site[field+reader] = answer[field]
    return rows


def family(label):
    if label == 'G75':
        return 'G75'
    if label == 'G13' or re.fullmatch(r'G57(?:\+G8)+\+G9[abu]?', label):
        return 'G13'
    return ''


def classify(row, reader, source):
    judges = READERS if reader == 'both' else (reader,)
    tips = [row['reading'+j] for j in judges]
    if not set(tips) <= TIPS:
        return 'tip not firm'
    if len(set(tips)) > 1:
        return 'tips disagree'
    if source == 'book':
        return row['outcome'], tips[0]
    endings = [family(row['next'+j]) for j in judges]
    if '' in endings:
        return 'no firm family'
    if len(set(endings)) > 1:
        return 'families disagree'
    return endings[0], tips[0]


def places(n13, n75, a):
    """Count assignments by number of free tips among the first n13 positions."""
    return Counter(sum(i < n13 for i in subset) for subset in combinations(range(n13+n75), a))


def decimal(x):
    return f'{float(x):.10g}' if x is not None else ''


def exact(tables):
    """Tables contain (free13, total13, free75, total75), one per scan."""
    mass = Counter({0: 1})
    observed = matched = variable = total = 0
    expected = weight = Fraction(0)
    for x, n13, y, n75 in tables:
        if not (n13 and n75):
            continue
        matched += 1
        total += n13 + n75
        variable += 0 < x+y < n13+n75
        weight += Fraction(n13*n75, n13+n75)
        observed += x
        expected += Fraction(n13*(x+y), n13+n75)
        counts = places(n13, n75, x+y)
        joint = Counter()
        for prior, multiplicity in mass.items():
            for new, ways in counts.items():
                joint[prior+new] += multiplicity*ways
        mass = joint
    ways = sum(mass.values())
    assert Fraction(sum(x*v for x, v in mass.items()), ways) == expected
    tail = sum(v for x, v in mass.items() if abs(x-expected) >= abs(observed-expected))
    difference = (observed-expected)/weight if weight else None
    return dict(matched_scans=matched, variable_scans=variable, matched_sites=total,
                observed=observed, expected=expected, weight=weight, difference=difference,
                percentage_points=decimal(100*difference if weight else None),
                tail=tail, placements=ways, p=decimal(Fraction(tail, ways) if weight else None))


def bounds(rows):
    """Unplanned sensitivity check. All 21 complete scans have three sites each way."""
    for bound, fill13, fill75 in [('lower', 'G3b', 'G3a'), ('upper', 'G3a', 'G3b')]:
        free = Counter()
        for r in rows:
            cell = classify(r, 'both', 'book')
            fill = fill13 if r['outcome'] == 'G13' else fill75
            tip = fill if isinstance(cell, str) else cell[1]
            free[r['scan'], r['outcome']] += tip == 'G3a'
        tables = [(free[s,'G13'], 3, free[s,'G75'], 3) for s in sorted({r['scan'] for r in rows})]
        yield dict(bound=bound, fill13=fill13, fill75=fill75, **exact(tables))


def main():
    rows = packet()
    summary, byscan, excluded, gaps = [], [], [], []
    for source in ('book', 'literal'):
        for reader in ('both', *READERS):
            counts = defaultdict(Counter)
            for row in rows:
                scan = row['scan']
                cell = classify(row, reader, source)
                if isinstance(cell, str):
                    excluded.append(dict(source=source, reader=reader, scan=scan, ink=row['ink'],
                                         reason=cell, book=row['outcome'], tip1=row['reading1'],
                                         tip2=row['reading2'], next1=row['next1'], next2=row['next2']))
                else:
                    counts[scan][cell] += 1
            tables = {}
            for scan in sorted({r['scan'] for r in rows}, key=int):
                c = counts[scan]
                x, y = c['G13','G3a'], c['G75','G3a']
                n, m = x+c['G13','G3b'], y+c['G75','G3b']
                tables[scan] = (x, n, y, m)
                byscan.append(dict(source=source, reader=reader, scan=scan, free13=x, total13=n,
                                   free75=y, total75=m, excluded=6-n-m,
                                   difference=Fraction(x,n)-Fraction(y,m) if n*m else None,
                                   weight=Fraction(n*m,n+m) if n+m else 0))
            for section in ('all', 'early', 'late'):
                sites = [r for r in rows if section == 'all' or r['batch'].startswith(section)]
                scans = sorted({r['scan'] for r in sites})
                selected = [tables[s] for s in scans]
                x, n, y, m = map(sum, zip(*selected))
                summary.append(dict(source=source, reader=reader, section=section,
                                    free13=x, total13=n, free75=y, total75=m,
                                    excluded=len(sites)-n-m, **exact(selected)))
                if reader == 'both':
                    for outcome in ('G13', 'G75'):
                        for tip in sorted(TIPS):
                            subset = [r for r in sites if classify(r, reader, source) == (outcome, tip)]
                            for judge in READERS:
                                values = [int(r['gap'+judge]) for r in subset if r['gap'+judge] != '?']
                                gaps.append(dict(source=source, section=section, outcome=outcome, tip=tip,
                                                 reader=judge, measured=len(values), missing=len(subset)-len(values),
                                                 median_px=median(values) if values else None,
                                                 sorted_px=' '.join(map(str, sorted(values)))))
    write('summary.tsv', summary)
    write('scans.tsv', byscan)
    write('excluded.tsv', excluded)
    write('gaps.tsv', gaps)
    write('bounds.tsv', list(bounds(rows)))


if __name__ == '__main__':
    main()

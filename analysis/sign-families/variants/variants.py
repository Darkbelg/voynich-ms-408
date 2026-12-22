"""Complete-run comparisons in the development partition only."""
from collections import Counter, defaultdict
from csv import DictReader
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / 'data' / 'development.tsv'
SYMBOLS = '■△'
FOCUS = ('◇▲', '●★✚')
CONTEXTS = [(p, s) for p in ('', '▲', '◇▲') for s in ('●✚', '●★✚')]


def families(rows):
    # The prefix and suffix identify the exact position, even for multiple targets.
    groups = defaultdict(lambda: [[], []])
    for row in rows:
        t = row['text']
        if '?' in t:
            continue
        for pos, sign in enumerate(t):
            if sign in SYMBOLS:
                key = (t[:pos], t[pos + 1:])
                groups[key][SYMBOLS.index(sign)].append(row)
    return groups


def summarize(groups):
    paired = [pair for pair in groups.values() if all(pair)]
    print('Families, paired, >=2 each, >=2 blocks each', len(groups), len(paired),
          sum(min(map(len, pair)) >= 2 for pair in paired),
          sum(all(len({r['block'] for r in side}) >= 2 for side in pair)
              for pair in paired))
    for fields in [('scan',), ('before', 'after')]:
        print('Paired with shared', fields,
              sum(bool({tuple(r[k] for k in fields) for r in a} &
                       {tuple(r[k] for k in fields) for r in b})
                  for a, b in paired))


def compare(groups):
    # Each cell contains counts [square, triangle]. All contexts are disjoint.
    totals = [Counter(), Counter()]
    strata = defaultdict(lambda: [Counter(), Counter()])
    for p, s in CONTEXTS:
        cells = []
        for j, middle in enumerate(('', '◆')):
            pair = groups.get((p, middle + s), ([], []))
            cells.append(tuple(map(len, pair)))
            if (p, s) != FOCUS:
                for i, side in enumerate(pair):
                    totals[j][i] += len(side)
                    for r in side:
                        strata[r['block'], p, s][j][i] += 1
                        if j == 0 and i == 1:
                            print('Exception', r['folio'], r['word'], r['text'],
                                  r['before'], r['after'])
        print(p + 'X' + s, 'without/with ◆ (■, △)', *cells)
    for label, cell in zip(('without ◆', 'with ◆'), totals):
        n = sum(cell.values())
        print('Excluding focus', label, cell[1], '/', n,
              f'{cell[1] / n:.1%}' if n else 'undefined')
    signs = Counter()
    for a, b in strata.values():
        if sum(a.values()) and sum(b.values()):
            diff = b[1] * a[0] - a[1] * b[0]
            signs['higher' if diff > 0 else 'lower' if diff < 0 else 'tie'] += 1
    print('Within block and context, △ share with ◆', dict(signs))


if __name__ == '__main__':
    with SOURCE.open(encoding='utf-8', newline='') as f:
        rows = list(DictReader(f, delimiter='\t'))
    for label, selected in [
        ('All', rows),
        ('Clear or segment edge', [r for r in rows if r['before'] in ('clear', 'start')
                                   and r['after'] in ('clear', 'end')]),
        ('Clear both sides', [r for r in rows if r['before'] == r['after'] == 'clear']),
    ]:
        print(label)
        groups = families(selected)
        summarize(groups)
        compare(groups)
    examples = {'19900406', '19901605', '18800806', '18800906', '19900803', '19900808'}
    for line, row in enumerate(rows, 2):
        if row['word'] in examples:
            print(line, *(row[k] for k in ('folio', 'row', 'word', 'text', 'before', 'after')))

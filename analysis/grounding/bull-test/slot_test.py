"""Test both fixed slots in the indexed bull pair. Run from any directory."""
from collections import defaultdict
from csv import DictReader
from pathlib import Path

A, B = '▲■✦▼▼▷', '▲■◆▲◈'
base = Path(__file__).resolve().parent


def read(name):
    with (base / name).open(encoding='utf-8') as file:
        yield from DictReader(file, delimiter='\t')


bands = defaultdict(list)
forms = {}
for r in read('inventory.tsv'):
    forms[r['run']] = '?' if (r['flags'] or '1' in r['tentative'] or '?' in r['signs']) else r['signs']
for r in read('../centres/rings.tsv'):
    p = forms[r['run']]
    assert (p != '?') == (r['known'] == '1')
    bands[r['folio'], r['band'], r['innermost'] == '1'].append((p, r['run']))
bulls = {'71v', '72r1'}
for mode in ('inner', 'wider', 'any'):
    pairs, runs, free = (defaultdict(set) for _ in range(3))
    print(mode)
    for (folio, band, inner), line in bands.items():
        if mode != 'any' and inner != (mode == 'inner'):
            continue
        stream = ''.join(p for p, _ in line)
        for form in (A, B, '◉●◈'):
            if form in stream * 2:
                free[form].add(folio)
        for (p, u), (q, v) in zip(line, line[1:] + line[:1]):
            runs[p].add(folio)
            if '?' not in (p, q):
                pairs[p, q].add(folio)
            if p == A or q == B:
                print(folio, band, u, v, p, q)
    for side, fixed in enumerate((A, B)):
        eligible = {f for pair in pairs if pair[side] == fixed for f in pairs[pair]}
        print(fixed, 'whole', sorted(runs[fixed]), 'ignoring boundaries', sorted(free[fixed]),
              'eligible non-bull', sorted(eligible - bulls))
    print('shared A or B pairs', [(k, sorted(v)) for k, v in pairs.items()
                                   if (k[0] == A or k[1] == B) and len(v) > 1])
    print('widest pair', max(pairs.items(), key=lambda item: len(item[1])))
    print('ram overlap', [k for k, v in pairs.items() if {'70v1', '71r'} <= v])
    print('dark ram successor', sorted(runs['◉●◈']), sorted(free['◉●◈']))

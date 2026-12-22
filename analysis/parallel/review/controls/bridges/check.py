"""Reproduce the double reading of the upper strokes on f38r."""
import hashlib
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from make_queue import BOOK, GUIDE, page_rows, read, save

sys.path.insert(0, str(GUIDE))
from plates import sheet, sources


def main():
    source = sources[75]
    with (BOOK.parents[1] / source['file']).open('rb') as f:
        assert hashlib.file_digest(f, 'sha256').hexdigest() == source['sha256']
    boxes = {i: (l, t, r, b) for i, _, _, _, a, l, t, r, b, _ in page_rows(75) if not a}
    ids = list(read(HERE / 'ids.tsv'))
    targets = list(read(HERE / 'locations.tsv'))
    order = [f'P{i:02}' for i in range(1, 19)]
    assert [r['region'] for r in ids] == [r['region'] for r in targets] == order
    rows = []
    panels = []
    for loc, pair in zip(targets, ids):
        xy = [boxes[int(i)] for i in pair['ink'].split()]
        union = [fn(v) for fn, v in zip((min, min, max, max), zip(*xy))]
        assert loc['file'] == source['file']
        assert union == [int(loc[k]) for k in ('left', 'top', 'right', 'bottom')]
        panels.append(dict(loc, scan=75, code=loc['region'], ink=pair['ink'].replace(' ', ' + ')))
        rows.append(dict(pair))
    for who in ('1', '2'):
        notes = list(read(HERE / f'{who}-raw.tsv'))
        assert [r['region'] for r in notes] == order
        for row, note in zip(rows, notes):
            assert note['contact'] in ('joined', 'gap', 'unclear') and note['observation'].strip()
            row[f'reader{who}'] = note['contact']
    save(HERE / 'comparison.tsv', rows)
    sheet(panels, HERE / 'pairs.png', across=3, width=355, height=215, zoom=3.3)
    print('Verified both accounts and all 18 rectangles on f38r.')


if __name__ == '__main__':
    main()

"""Reproduce the two unretouched extracts and the opening spacing checks."""
import csv
import hashlib
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
with (ROOT / 'index.csv').open() as source:
    item = next(row for row in csv.DictReader(source) if row['order'] == '36')
assert item['yale_label'] == '18v' and item['image_id'] == '1006109'
scan = ROOT / item['file']
assert hashlib.sha256(scan.read_bytes()).hexdigest() == item['sha256']
with Image.open(scan) as im:
    assert im.size == (2846, 3781)
    im.crop((990, 375, 2720, 770)).save(HERE/'context.png')
    im.crop((1380, 410, 1975, 654)).save(HERE/'openings.png')
    gray = im.convert('L')

# These windows come from the visual examination. They restrict the search
# to the body, excluding the more generous extents of the tails and loops.
windows = {
    1: ((492, 532), [(1458,1469), (1474,1484), (1490,1520),
                     (1521,1553), (1554,1591), (1605,1665),
                     (1666,1694), (1695,1732), (1740,1783)]),
    2: ((577, 597), [(1446,1486), (1487,1516), (1517,1534),
                     (1535,1553), (1554,1572), (1573,1602),
                     (1621,1651), (1652,1683), (1694,1726)]),
}
with (HERE/'gaps.tsv').open('w') as stream:
    writer = csv.writer(stream, delimiter='\t', lineterminator='\n')
    writer.writerow(['line', 'gray_below', 'body_window', 'first_x', 'last_x', 'clear_columns_before'])
    for line, ((y0, y1), boxes) in windows.items():
        for threshold in (117, 140):
            prev = None
            for x0, x1 in boxes:
                # Single dark columns are accepted, so paper texture can
                # reduce a gap. These are projections, not word boundaries.
                cols = [x for x in range(x0, x1+1)
                        if min(gray.getpixel((x, y)) for y in range(y0, y1+1)) < threshold]
                writer.writerow([line, threshold, f'{x0},{y0}-{x1},{y1}',
                                 cols[0], cols[-1], cols[0]-prev-1 if prev else ''])
                prev = cols[-1]

# Compare with the published inventory only after freezing the reports.
for name in ['independent', 'plant', 'comparison']:
    digest, filename = (HERE / f'{name}.sha256').read_text().split()
    assert hashlib.sha256((HERE / filename).read_bytes()).hexdigest() == digest

selected = set(range(131701,131730)) | set(range(131801,131830))
for name in ['plant.tsv', 'comparison.tsv']:
    with (HERE / name).open() as f:
        for record in csv.DictReader(f, delimiter='\t'):
            lo,hi = map(int, record['ink'].split('–'))
            selected.update(range(lo,hi+1))

current = ROOT / 'analysis/dictionary/10-review/visual/symbols/current'
def read_table(filename):
    with (current / filename).open() as f:
        yield from csv.DictReader(f, delimiter='\t')

book = [row for row in read_table('locations.tsv') if int(row['ink']) in selected]
assert set(int(row['ink']) for row in book) == selected
codes = {r['code'] for r in read_table('key.tsv')}
assert all(not r['code'] or r['code'] in codes for r in book)
held = {int(r['ink']) for r in read_table('held.tsv')}
assert {int(r['ink']) for r in book if r['status']=='open'} == selected & held
runs = {r['word'] for r in book}
bounds = {r['word']:r for r in read_table('words.tsv') if r['word'] in runs}
with (HERE/'current.tsv').open('w') as stream:
    writer = csv.DictWriter(stream, fieldnames=[*book[0],'before_run','after_run'],
                            delimiter='\t', lineterminator='\n')
    writer.writeheader()
    for row in book:
        run = bounds[row['word']]
        writer.writerow(dict(row, before_run=run['before'], after_run=run['after']))

used_scans = {row['scan'] for row in book}
with (ROOT / 'index.csv').open() as source, (HERE/'sources.tsv').open('w') as out:
    index = csv.DictReader(source)
    writer = csv.DictWriter(out, fieldnames=[*index.fieldnames,'institution','retrieval_date'],
                            delimiter='\t', lineterminator='\n')
    writer.writeheader()
    for row in index:
        if row['order'] not in used_scans:
            continue
        assert hashlib.sha256((ROOT / row['file']).read_bytes()).hexdigest() == row['sha256']
        row['file'] = '../../../' + row['file']
        writer.writerow(dict(row, institution='Yale University Library',
                             retrieval_date='Existing local TIFF, date absent from index'))
print(f'{len(book)} locations, {len(runs)} runs, {len(used_scans)} TIFF files checked')

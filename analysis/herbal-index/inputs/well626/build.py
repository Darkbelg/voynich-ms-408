"""Rebuild from the repository root with Python, Pillow and Poppler."""
import csv
import json
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

from PIL import Image

folder = Path('analysis/herbal-index/inputs/well626')
source = Path('analysis/medieval-reference/cases/french')
register = source / 'sources.tsv'
metadata = json.loads((source / 'originals/manifest.json').read_text())
folios = ['Cover'] + [next(iter(item['label'].values()))[0] for item in metadata['items']]
assert len(folios) == 647
pdf = source / 'originals/MS626.pdf'
with register.open() as stream:
    url = next(r['url'] for r in csv.DictReader(stream, delimiter='\t')
               if r['path'] == 'originals/MS626.pdf')

# Manual positions on 176 by 256 contact sheets. The key is PDF page,
# column and initial top position, even where we adjust the final crop.
names = {}
with (folder / 'names.tsv').open() as stream:
    for key, name, common, note in csv.reader(stream, delimiter='\t'):
        assert key not in names
        names[key] = name, common, note
regions = {}
for token in (folder / 'regions.txt').read_text().split():
    page, side, top, bottom = re.fullmatch(r'(\d+)([lr])(\d+)-(\d+)', token).groups()
    regions.setdefault(int(page), []).append((side, int(top), int(bottom)))

horizontal = {
    '20l22': (6, 100), '52l139': (14, 89), '52r121': (90, 163),
    '54l22': (15, 90), '54r20': (94, 165), '57l19': (10, 85), '57r30': (82, 162),
    '60l16': (15, 98), '60r23': (97, 165), '133r181': (70, 167),
    '141l28': (7, 32), '141l72': (7, 32), '172r20': (67, 166),
    '200l30': (5, 102), '213r29': (86, 167), '216l83': (12, 90),
    '301r100': (81, 170), '313r119': (85, 173), '326r51': (78, 171),
    '366l118': (9, 85), '366r124': (81, 159), '395r73': (78, 173),
    '409l12': (2, 95), '416r34': (77, 176), '422r137': (72, 174),
    '425r149': (91, 165), '439l17': (3, 98), '440r19': (76, 176),
    '448l38': (4, 81), '448r151': (73, 165), '459l110': (4, 110),
    '459r129': (96, 165), '471l122': (12, 89), '471r100': (78, 169),
    '477l102': (12, 104), '482r133': (70, 176), '482l104': (9, 94),
    '485l70': (12, 100), '485r83': (98, 159), '488l123': (8, 76),
    '491l146': (14, 93), '496r9': (65, 171), '502r79': (70, 161),
    '503l130': (12, 108), '511l109': (9, 101), '514r65': (69, 169),
    '516l7': (4, 95), '521l140': (14, 146),
}
vertical = {
    '90r26': (21, 100), '90r95': (94, 174), '133r181': (173, 246),
    '141l28': (26, 76), '141l72': (73, 142), '193l91': (83, 196),
    '391r53': (48, 136), '391r132': (132, 226),
    '416r34': (29, 136), '440r19': (17, 136), '482r133': (132, 248),
}
fields = 'id book title date location status label common taxon image box original url register note'.split()
rows = []
audit = []
(folder / 'pages').mkdir(exist_ok=True)


def get_page(work, n):
    dest = folder / f'pages/{n:03}.jpg'
    if not dest.exists():
        raw, = Path(work).glob(f'p-{n:03}-*.jpg')
        with Image.open(raw) as im:
            assert im.height == 1024
            resized = im.resize((round(im.width * 1.25), 1280), Image.Resampling.LANCZOS)
            resized.save(dest, quality=95, subsampling=0)
    with Image.open(dest) as im:
        return dest, im.size


def exclusion(n):
    if n <= 5 or n >= 633:
        return 'Front or back matter, binding or reference shot'
    if n == 6:
        return 'Decorative border and vignettes'
    if n >= 524:
        return 'No separate plant selected in closing text or subsequent material'
    if n in (12, 18, 24, 47, 65, 108, 131, 336, 451, 509):
        return 'Figure or landscape without separate plant subject'
    if n in (32, 93, 132, 174, 235, 276, 401):
        return 'Undifferentiated substance or mineral'
    if n in (40, 82, 124, 322, 323, 378, 379, 461):
        return 'Animal, coral or object'
    if n in (426, 449):
        return 'Apparent reverse-side image'
    return 'No separate plant illustration selected'


with TemporaryDirectory() as work:
    if any(not (folder / f'pages/{n:03}.jpg').exists() for n in regions):
        subprocess.run(['pdfimages', '-j', '-f', '2', '-p', pdf, work + '/p'], check=True)
    for n, folio in enumerate(folios, 1):
        ids = []
        for j, (side, t, b) in enumerate(regions.get(n, []), 1):
            ident = f'well626-{n:03}-{j:02}'
            ids.append(ident)
            dest, (w, h) = get_page(work, n)
            position = 'left' if side == 'l' else 'right'
            if sum(s == side for s, _, _ in regions[n]) > 1:
                position += ' upper' if t == min(y for s, y, _ in regions[n] if s == side) else ' lower'
            key = str(n) + side + str(t)
            x0, x1 = horizontal.get(key, (7, 96) if side == 'l' else (80, 171))
            y0, y1 = vertical.get(key, (max(0, t - 4), min(249, b + 4)))
            rect = (round(x0 * w / 176), 5 * y0, round(x1 * w / 176), 5 * y1)
            assert 0 <= rect[0] < rect[2] <= w and 0 <= rect[1] < rect[3] <= h
            name, common, note = names.pop(key)
            status = 'named' if name or common else 'unnamed'
            if note.startswith('?'):
                status = 'uncertain'
                note = note[1:]
            if name and not note:
                note = 'Provisional reading of adjacent entry. See page for placement.'
            rows.append(dict(
                id=ident, book='well626', title='Wellcome MS.626', date='c. 1470',
                location=f'f. {folio}, {position} (PDF p. {n})', status=status,
                label=name, common=common, image=dest, box=','.join(map(str, rect)),
                original=f'{pdf}#page={n}', url=f'{url}#page={n}',
                register=f'{register}#L5', note=note,
            ))
        audit.append([n, folio, len(ids), '|'.join(ids) if ids else exclusion(n)])

assert not names and len(rows) == 410 and len(audit) == 647
assert len(set(row['id'] for row in rows)) == len(rows)
with folder.with_suffix('.tsv').open('w') as stream:
    writer = csv.DictWriter(stream, fields, delimiter='\t', lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
with (folder / 'coverage.tsv').open('w') as stream:
    writer = csv.writer(stream, delimiter='\t', lineterminator='\n')
    writer.writerow(['pdf_page', 'canvas_label', 'pictures', 'review'])
    writer.writerows(audit)
print(len(rows), sum(r['status'] == 'named' for r in rows), len(regions))

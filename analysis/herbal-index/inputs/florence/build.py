"""Reproduce the Florence BL 2 106 inventory from saved label readings."""
import csv
import hashlib
from collections import defaultdict
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
BASE = Path('analysis/north-italy/herbals')
REG = BASE / 'sources.tsv'
HEADER = 'id book title date location status label common taxon image box original url register note'.split()

# Drawings marked on review images resized to 900 x 1200. Frames can overlap.
SPLITS = {
    96: [('left', 305, 61, 596, 933), ('right', 603, 95, 862, 914)],
    100: [('left', 308, 60, 593, 800), ('right', 558, 153, 879, 740)],
    103: [('upper', 62, 40, 573, 654), ('lower', 423, 498, 753, 1167)],
    131: [('upper centre', 144, 22, 597, 619), ('outer branches', 56, 278, 719, 1019)],
    147: [('left', 98, 29, 600, 965), ('right', 422, 30, 815, 1163)],
    169: [('left', 25, 205, 351, 1012), ('right', 270, 232, 618, 1169)],
    279: [('left', 30, 209, 328, 1169), ('right', 336, 184, 665, 1172)],
}
SINGLE = {
    268: ('lower', 251, 406, 837, 1168),
    269: ('single leaf', 242, 154, 451, 475),
}
# Separate headings supply spelling variants in the same manuscript.
VARIANTS = {
    11: 107, 30: 113, 35: 114, 38: 115, 41: 116, 45: 116, 46: 117,
    48: 118, 49: 118, 50: 118, 54: 120, 55: 120, 59: 121, 63: 123,
    69: 125, 71: 126, 77: 128,
}
NOTES = {
    50: 'Human figure, dog and attendant belong to one composition.',
    52: 'Shoots joined by one horizontal root.',
    53: 'Compare parois[c/t]as in analysis/north-italy/herbals/check.md, entry 43 on scan 120.',
    56: 'Hand-shaped root. Abbreviation expanded. Compare analysis/north-italy/herbals/findings.md, entry 46.',
    58: 'Blade-like objects flank the plant.',
    71: 'Face above a curled root. See also analysis/north-italy/herbals/check.md, entry 61.',
    96: 'One numbered entry. Separate upper captions and the index on scan 263 distinguish the two drawings.',
    100: 'One shared caption and number 90. No separate identification of either form.',
    103: 'Two captions. Only the upper drawing is numbered.',
    131: 'Two separately rooted plants. Rectangular crops overlap.',
    147: 'Two plants with separate captions. Leaf tips overlap the neighbouring crop.',
    152: 'The separate curled shape is labelled limaca.',
    169: 'Two distinct plants. The left one is uncoloured.',
    268: 'Plant among text. Compare the similar caption on scan 70.',
    269: 'A single green leaf set into the text.',
    279: 'Two outline drawings. Only the sex distinctions in the captions are clear.',
}
EXCLUSIONS = [
    (1, 10, 'Front matter, ownership marks or text'),
    (107, 129, 'Text on the numbered plants'),
    (132, 137, 'Text and notes'),
    (155, 155, 'Text'),
    (172, 196, 'Text and notes'),
    (197, 197, 'Text with partial view through cutout at foot'),
    (206, 212, 'Text and notes'),
    (222, 231, 'Text and notes'),
    (247, 248, 'Text and notes'),
    (252, 260, 'Text and notes'),
    (261, 266, 'Name index'),
    (267, 267, 'Text and notes'),
    (270, 278, 'Text and notes'),
    (280, 284, 'Text or notes'),
    (285, 289, 'End matter and binding'),
]


def build():
    with REG.open(encoding='utf-8') as src:
        sources = {r['path']: (i, r) for i, r in enumerate(csv.DictReader(src, delimiter='\t'), 2)
                   if r['path'].startswith('originals/firenze/') and r['sha256']}
    labels = defaultdict(list)
    for line in (HERE / 'readings.txt').read_text(encoding='utf-8').splitlines():
        n, name = line.split(' ', 1)
        labels[int(n)].append(name)
    omitted = {n: reason for a, b, reason in EXCLUSIONS for n in range(a, b + 1)}
    assert len(sources) == 289 and set(omitted).isdisjoint(labels)
    rows, audit = [], []
    for n in range(1, 290):
        key = f'originals/firenze/{n:04}.jpg'
        path = BASE / key
        line, meta = sources[key]
        assert hashlib.sha256(path.read_bytes()).hexdigest() == meta['sha256']
        with Image.open(path) as im:
            w, h = im.size
        stamp = f'{REG}#L{line}'
        if n in omitted:
            audit.append((n, path, stamp, 0, omitted[n]))
            continue
        boxes = SPLITS.get(n, [SINGLE.get(n, ('',))])
        assert len(boxes) == len(labels[n]), n
        audit.append((n, path, stamp, len(boxes), ' | '.join(labels[n])))
        for j, ((position, *coords), label) in enumerate(zip(boxes, labels[n]), 1):
            box = ','.join(str(round(c * scale)) for c, scale in zip(coords, (w/900, h/1200)*2))
            note = NOTES.get(n, '')
            if n in VARIANTS:
                note = (f'Second spelling from the heading on scan {VARIANTS[n]}, entry {n-10}. ' + note).strip()
            if '?' in label:
                note = ('Tentative lettering. ' + note).strip()
            rows.append(dict(
                id=f'florence-{n:04}-{j:02}', book='florence', title='Florence, Biblioteca di Scienze, Botanica BL 2 106',
                date='late 14th to early 15th century', location=f'Scan {n:04}' + (f', {position}' if position else ''),
                status='named', label=label, image=path, box=box, original=path, url=meta['url'],
                register=stamp, note=('Manuscript caption. ' + note).strip()))
    with (HERE / 'coverage.tsv').open('w', encoding='utf-8', newline='') as dst:
        writer = csv.writer(dst, delimiter='\t', lineterminator='\n')
        writer.writerow(['scan', 'image', 'register', 'pictures', 'labels_or_exclusion'])
        writer.writerows(audit)
    with (HERE.parent / 'florence.tsv').open('w', encoding='utf-8', newline='') as dst:
        writer = csv.DictWriter(dst, fieldnames=HEADER, delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    print(f'{len(audit)} scans, {len(labels)} illustrated, {len(rows)} pictures')


if __name__ == '__main__':
    build()

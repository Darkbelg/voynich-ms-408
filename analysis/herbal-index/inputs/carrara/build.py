"""Reconcile the inspected Carrara drawings with the BL catalogue. Run from repo root."""
from collections import defaultdict
import csv
from hashlib import sha256
from html import unescape
from pathlib import Path
import re

from PIL import Image

HERE = Path('analysis/herbal-index/inputs/carrara')
SOURCE = Path('analysis/garda-languages/books')
REGISTER = SOURCE / 'sources.csv'
FIELDS = 'id book title date location status label common taxon image box original url register note'.split()


def write(path, fields, records):
    with path.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(records)


def originals():
    files = {}
    with REGISTER.open(encoding='utf-8', newline='') as stream:
        reader = csv.DictReader(stream)
        for row in reader:
            name = Path(row['file']).name
            if re.fullmatch(r'carrara(?:-\d{3}\.jpg|\.html)', name):
                path = SOURCE / row['file']
                assert sha256(path.read_bytes()).hexdigest() == row['sha256'], path
                files[name] = dict(row, image=str(path), register=f'{REGISTER}#L{reader.line_num}')
    return files


def catalogue(path):
    plain = ' '.join(unescape(re.sub('<[^>]*>', ' ', path.read_text(encoding='utf-8'))).split())
    section = plain.split('The plants depicted are: ')[1].split(' Plant names are listed')[0]
    entries = re.split(r'(?=f\. \d+[rv]:)', section)[1:]
    assert len(entries) == 54
    by_folio = defaultdict(list)
    for entry in entries:
        folio, rest = entry.strip().split(': “')
        label, detail = rest.split('”')
        detail = detail.strip(' ,;')
        source = (folio, label, detail)
        if label == 'Del citron':
            folio = 'f. 4r'  # f. 4v in catalogue, check scans 018–019
        if source not in by_folio[folio]:
            by_folio[folio].append(source)
        else:
            assert folio == 'f. 94r' and label == 'De la viola'
    assert all(len(items) == 1 for items in by_folio.values())
    return {f: items[0] for f, items in by_folio.items()}


def names(scan, detail, position):
    """Keep collective identifications collective unless a positional inference is stated."""
    if scan == 25:
        pairs = re.findall(r'([^,()]+?) \(([^()]+)\)', detail.split('; ')[1])
        common, taxon = pairs[['left', 'centre', 'right'].index(position)]
        return common.strip(), taxon + (' ?' if position == 'centre' else ''), (
            'Position inferred from catalogue order and visible features. BL lists the three together.')
    if scan == 35:
        return ('wormwood?|Roman wormwood?|sea wormwood?',
                '|'.join(s + ' ?' for s in re.findall(r'\((Artemisia [^()]+)\)', detail)), '')
    if scan == 58:
        return ('species of tamarisk|false tamarisk?', 'Tamarix Gallica L. ?|Myricaria Germanica L. ?', '')
    if scan == 68:
        return detail, '', ''
    if scan == 106:
        detail = detail.replace(', Lithospermum', '; Lithospermum')
    common, taxon = detail.split('; ')
    note = ''
    if scan in (115, 332):
        common = common.replace(' and ', '|')
        taxon = taxon.replace(' and ', '|')
        note = 'Both names apply to the page in the catalogue. Individual assignments remain open.'
    if scan == 123:
        taxon = taxon.replace(' (also known as ', '|').removesuffix(')')
        note = 'BL lists the second name as a synonym.'
    if scan == 33:
        taxon += ' ?'
    return common.replace(' or ', '|'), taxon, note


def main():
    files = originals()
    entries = catalogue(Path(files['carrara.html']['image']))
    drawn = defaultdict(list)
    for line in (HERE / 'pictures.txt').read_text(encoding='utf-8').splitlines():
        if line and not line.startswith('#'):
            scan, position, box, note = line.split(' ', 3)
            drawn[int(scan)].append((position, box, note))
    records = []
    audit = []
    used = set()
    for scan in range(1, 601):
        source = files[f'carrara-{scan:03d}.jpg']
        folio = source['location']
        ids = []
        if folio in entries:
            used.add(folio)
            cited, label, detail = entries[folio]
            if scan == 38:
                reason = 'Excluded bath sponge, listed among the plants in the BL catalogue.'
            else:
                assert scan in drawn, folio
                reason = 'Indexed'
        else:
            assert scan not in drawn
            cited, label, detail = '', '', ''
            reason = 'No separate plant illustration seen'
            if scan in (209, 302, 498, 544):
                reason = 'Foliage ornament only'
            elif scan <= 17 or scan >= 590:
                reason = 'No plant illustration in preliminary or end matter'
        for i, (position, box, note) in enumerate(drawn.get(scan, []), 1):
            with Image.open(source['image']) as image:
                a, b, c, d = map(int, box.split(','))
                assert 0 <= a < c <= image.width and 0 <= b < d <= image.height
            common, taxon, qualifier = names(scan, detail, position)
            identifier = f'carrara-{scan:03d}-{i:02d}'
            ids.append(identifier)
            records.append(dict(
                id=identifier, book='carrara', title='British Library, Egerton MS 2020',
                date='c. 1390–1404', location=f'{folio}, {position} (scan {scan:03d})',
                status='named', label=label, common=common, taxon=taxon,
                image=source['image'], box=box, original=source['image'],
                url=source['original'], register=source['register'],
                note=' '.join(s for s in (note, qualifier, 'Names from the BL catalogue (Sarah R. Kyle).') if s)))
        audit.append(dict(scan=f'{scan:03d}', location=folio, result=reason, ids='|'.join(ids),
                          catalogue_folio=cited, label=label, catalogue_detail=detail,
                          image=source['image'], register=source['register']))
    assert used == set(entries)
    assert len(records) == 59 and len(drawn) == 52
    write(HERE.parent / 'carrara.tsv', FIELDS, records)
    write(HERE / 'coverage.tsv', list(audit[0]), audit)
    print(f'{len(audit)} scans, {len(drawn)} indexed pages, {len(records)} pictures')


if __name__ == '__main__':
    main()

"""Rebuild from the offline archive, from the project root."""
import csv
import subprocess
from pathlib import Path
from hashlib import sha256
from PIL import Image, ImageChops

HERE = Path("analysis/herbal-index/inputs/tacuinum")
VIENNA = Path("analysis/medieval-reference/cases/latin")
PLATES = Path("analysis/canister-parallels/pharmacy_ms")
HEADER = 'id book title date location status label common taxon image box original url register note'.split()


def sources(folder):
    with (folder / "sources.tsv").open(encoding="utf-8") as file:
        return {r['path']: (r, f'{folder}/sources.tsv#L{i}') for i, r in enumerate(csv.DictReader(file, delimiter='\t'), 2)}


def verify(folder, source):
    path = folder / source["path"]
    assert sha256(path.read_bytes()).hexdigest() == source['sha256'], path
    return str(path)


def box(image):
    # Find the lines of the red frame near the four expected edges.
    w, h = image.size
    r, g, b = image.convert("RGB").split()
    red = ImageChops.subtract(r, ImageChops.lighter(g,b)).point(lambda v: 255 if v>55 else 0)
    x = list(red.resize((w,1), Image.Resampling.BOX).tobytes())
    y = list(red.resize((1,h), Image.Resampling.BOX).tobytes())
    def peak(values,start,end):
        return max(range(start,end), key=values.__getitem__)
    left, right = peak(x, 90, 430), peak(x, 1090, 1490)
    top, bottom = peak(y, 100, 430), peak(y, 1230, 1640)
    assert 930 < right-left < 1200 and 1040 < bottom-top < 1320, (image.filename, left,top,right,bottom)
    return (left-30,top-30,right+30,bottom+30)


def write(path, fields, rows):
    with path.open('w', encoding='utf-8', newline='') as f:
        writer=csv.DictWriter(f, fieldnames=fields, delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def excluded(n):
    if n < 12:
        return 'Binding, preliminary leaves, index or prologue'
    if n >= 217:
        return 'End matter or calibration image'
    if n in (89,90,92,93,94,109,110,129,130,131,132,174,176,177,185,187,190,191,193,194,214):
        return 'Prepared product, clothing or shop. No clear separate botanical material'
    if n in (117,118,119,120,121,122,123,125,126,127,133,135,136,138,139,140,141,142,143,144,145,146,147,167,171,172,178,180,182,184,195,198,200,201,202,208):
        return 'Trees or shrubs in setting'
    return 'No distinct plant subject observed'


def other_witnesses(plates):
    paris = ('tacuinum-paris', 'Paris, BnF Latin 9333', '15th century')
    rome = ('tacuinum-rome', 'Rome, Casanatense 4182', 'late 14th century?')
    liege = ('tacuinum-liege', 'Liège, Université MS 1041', '')
    src, register = plates['originals/20707.webp']
    photo = verify(PLATES,src)
    yield dict(id='tacuinum-paris-044r',book=paris[0],title=paris[1],date=paris[2],
               location='f. 44r, shop',status='uncertain',label='Rizon, Orisa.|Ricon',
               common='rice',image=photo,original=photo,url=src['url'],register=register,
               note='Shop goods. Name from MediManus, edition.html lines 349–351. Dire PDF p. 59 reads rice in sacks. Individual grains unclear.')
    illustrations = [
        (paris, '054r', 'f. 54r', 100, '188,220,780,825', 'Passule', 'raisin', 'uncertain',
         'Shop scene. Dried grapes inferred from heading. Cf. MediManus lines 429–431.'),
        (paris, '054v', 'f. 54v', 125, '155,213,813,849', 'Ficus Cice|Ficus sice', 'dried fig', 'named',
         'Dire caption and MediManus lines 433–435 differ in spelling. Baskets. Dire also proposes hanging coriander roots.'),
        (rome, '105', 'tav. 105', 99, '157,190,800,887', 'Passule', 'raisin', 'uncertain',
         'Dark goods in a box on the counter. Dried grapes inferred from heading.'),
        (rome, '179', 'tav. 179', 126, '140,184,800,929', 'Zucharum', 'coriander?', 'uncertain',
         'Sugar shop. Dire proposes coriander roots (p. 59) or leaves (p. 126) among the hanging bundles. Candles also present.'),
        (liege, '086', 'f. 86', 124, '125,104,823,883', 'Casia fistula', 'cassia?', 'uncertain',
         'Long rods on the counter. Their identification as pods remains uncertain. Cf. Dire p. 74 on shop contents.')
    ]
    src, register = plates["originals/57064.pdf"]
    pdf = PLATES / src['path']
    for (book,title,date), number, location, page, crop, label, common, status, note in illustrations:
        stem = HERE / f'dire-{page:03}'
        subprocess.run(['pdftoppm', '-scale-to', '1340', '-singlefile', '-jpeg',
                        '-jpegopt','quality=95','-f',str(page),str(pdf),str(stem)],check=True)
        image=stem.with_suffix('.jpg')
        with Image.open(image) as im:
            assert im.size == (947,1340)
        yield dict(id=f'{book}-{number}',book=book,title=title,date=date,
                   location=f'{location}, Dire PDF p. {page}',status=status,label=label,
                   common=common,image=str(image),box=crop,original=f'{pdf}#page={page}',
                   url=f"{src['url']}#page={page}",register=register,note=f'Dire caption. {note}')


def main():
    rows, audit, entries = [], [], {}
    for line in (HERE/'entries.txt').read_text(encoding="utf-8").splitlines():
        n, label, common, gloss, note, status = (line.split(';')+['']*5)[:6]
        assert int(n) not in entries
        entries[int(n)]=(label,common,gloss,note,status or 'named')
    vienna = sources(VIENNA)
    plates = sources(PLATES)
    verify(PLATES,plates["originals/57064.pdf"][0])
    verify(VIENNA,vienna["originals/vmanifest.json"][0])
    for n in range(1,225):
        src, register=vienna[f'originals/c{n:03}.jpg']
        image=verify(VIENNA,src)
        key=f'tacuinum-{n:03}'
        location=f'f. {(n-3)//2}{"r" if n%2 else "v"}, canvas {n}' if 7<=n<=216 else f'canvas {n}'
        if n not in entries:
            audit.append(dict(location=location, image=image, entry='', reason=excluded(n)))
            continue
        label, common, gloss, note, status=entries[n]
        if gloss:
            note=f'{note} Cf. Dire, PDF p. {gloss}.'.strip()
        with Image.open(image) as im:
            bbox=','.join(map(str,box(im)))
        rows.append(dict(id=key,book='tacuinum', title='Vienna, ÖNB Cod. Ser. n. 2644',
            date='1380–1399',location=location,status=status,label=label,common=common,
            taxon='',image=image,box=bbox,original=image,url=src['url'],register=register,note=note))
        audit.append(dict(location=location, image=image, entry=key,reason=status))
    assert set(entries) == {int(r['id'].split('-')[-1]) for r in rows}
    rows.extend(other_witnesses(plates))
    assert len({r['id'] for r in rows}) == len(rows)
    for row in rows:
        assert all('\n' not in value and '\t' not in value for value in row.values())
        with Image.open(row['image']) as image:
            if row.get('box'):
                l,t,r,b=map(int,row['box'].split(','))
                assert 0<=l<r<=image.width and 0<=t<b<=image.height
            image.verify()
    write(HERE/'coverage.tsv', 'location image entry reason'.split(), audit)
    write(HERE.with_suffix('.tsv'),HEADER,rows)
    print(f'{len(rows)} pictures. {len(audit)} Vienna canvases screened.')


if __name__ == '__main__':
    main()

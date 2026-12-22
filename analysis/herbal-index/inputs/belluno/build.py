"""Publish manually selected Bellunensis pictures with the BL register."""
import csv
import hashlib
from collections import Counter, defaultdict
from pathlib import Path
from PIL import Image

D = Path('analysis/herbal-index/inputs/belluno')
B = Path('analysis/garda-languages/books')
books = B/'sources.csv'
extras = B.parent/'sources.csv'
astro = Path('analysis/north-italy/astroherbs/sources.tsv')
fields = 'id book title date location status label common taxon image box original url register note'.split()

def records(reg):
    with reg.open(newline='') as f:
        for i, row in enumerate(csv.DictReader(f, delimiter='\t' if reg == astro else ','), 2):
            url = row.get('original') or row['url']
            if 'vdc_100165293032.' not in url:
                continue
            file = reg.parent / (row.get('file') or row['path'])
            assert hashlib.sha256(file.read_bytes()).hexdigest() == row['sha256']
            yield url.split('/full/')[0], file, url, f'{reg}#L{i}', row.get('location')

def write(file, rows, keys):
    with file.open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=keys, delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

def spread():
    path = D/'053v-054r.jpg'
    with Image.open(B/'originals/belluno-124.jpg') as left, Image.open(B/'originals/belluno-125.jpg') as right:
        out = Image.new('RGB', (740+right.width-31,1024))
        out.paste(left.crop((0,0,740,1024)))
        out.paste(right.crop((31,0,right.width,1024)), (740,0))
        out.save(path, quality=95)
    return path

def omitted(i):
    if i == 124:
        return 'Left half of belluno-125-01, shown in combined image'
    if i <= 18 or i >= 315:
        return 'Binding or end matter'
    if i in (38,106,120,308,314):
        return 'No drawing visible'
    if i in (133,143,156,158,160,161,178,179,182,262,264):
        return 'Show-through or transfer from opposite side'
    if i in (263,265,266,267,269,277):
        return 'Non-plant illustration'
    return 'Writing or lists, no independent plant drawing located'

def main():
    pages = list(records(books))
    assert len(pages)==331
    by_id = {page[0]:i for i,page in enumerate(pages,1)}
    assert len(by_id)==331
    copies = defaultdict(list)
    for reg in (extras,astro):
        for key,file,url,ref,_ in records(reg):
            copies[by_id[key]].append(ref)
    assert sum(map(len,copies.values())) == 33  # three larger early images and 30 references
    pics = defaultdict(list)
    for line in (D/'readings.txt').read_text().splitlines():
        content,_,note = line.partition(' #')
        num,position,crop,label = content.split(maxsplit=3)
        pics[int(num)].append((position,crop,label,note))
    assert set(pics) <= set(range(1,332))
    rows, audit = [], []
    for i,(_,file,url,ref,folio) in enumerate(pages,1):
        assert file.name == f'belluno-{i:03}.jpg'
        with Image.open(file) as im:
            width,height = im.size
        for index,(pos,crop,label,note) in enumerate(pics[i],1):
            box = ''
            if crop != '-':
                l,t,r,b = [int(x)*4 for x in crop.split(',')]
                assert 0<=l<r<=width and 0<=t<b<=height,(i,crop,width,height)
                box = f'{l},{t},{r},{b}'
            loc = f'{folio}, scan {i:03}' if i != 125 else 'ff. 53v–54r, scans 124–125'
            if pos != '-':
                loc += ', '+pos.replace('-',' ')
            if label == '-':
                label = ''
            common = {(88,1):'Edelweiss?',(212,1):'Carline thistle'}.get((i,index),'')
            status = 'named' if label or common else 'unnamed'
            if i == 37:
                status = 'uncertain'
            if label and i != 116:
                note = ('Tentative caption reading. ' if '?' in label or '…' in label else 'Local reading of the page. ') + note
            rows.append(dict(id=f'belluno-{i:03}-{index:02}',book='belluno',
                title='British Library Add MS 41623 (Codex Bellunensis)',date='1400–1440',
                location=loc,status=status,label=label,common=common,taxon='',
                image=spread() if i==125 else file,box=box,original=file,url=url,register=ref,note=note.strip()))
        audit.append(dict(scan=f'{i:03}',folio=folio,pictures=len(pics[i]),
            decision='Included' if pics[i] else omitted(i),original=file,url=url,register=ref,
            other_register_rows='|'.join(copies[i])))
    assert len(set(r['id'] for r in rows)) == len(rows)
    write(D/'coverage.tsv',audit,audit[0])
    write(D.with_suffix('.tsv'),rows,fields)
    print(len(audit),'views,',sum(bool(a['pictures']) for a in audit),'primary pages,',len(rows),'pictures',Counter(r['status'] for r in rows))

if __name__ == '__main__':
    main()

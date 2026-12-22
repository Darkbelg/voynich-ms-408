"""Reproduce the M.873 plant inventory and page audit, run from the project root."""
from pathlib import Path
import csv
import hashlib
import html
import re
from PIL import Image

HERE = Path('analysis/herbal-index/inputs/m873')
US = Path('analysis/north-italy/us')
BASE = US / 'originals/m873'
REGISTER = US / 'sources.tsv'
HEADER = 'id book title date location status label common taxon image box original url register note'.split()

# Subject indices follow explicit <br> breaks in the Morgan descriptions.
LANDSCAPE = {
    (2,1): 'Unlabelled trees and smaller plants in the upper gold-mining scene (AURUM).',
    (2,3): 'Trees at left in the lower mining scene (ARGENTUM UIUUM).',
    (5,2): 'Small herbs on the rock face in the ALUMEN scene.',
    (8,1): 'Trees and flowers on the rocks in the ANTIMONIUM scene.',
    (17,1): 'Small trees at left in the AURIPIGMENTUM scene.',
    (31,2): 'Unlabelled trees and herbs in the lower BOLI ARMENICI scene.',
}
NOTES = {
    (1,2): 'Branches in the stream scene.',
    (29,1): 'The two pictures have separate roots and inscriptions.',
    (31,1): 'Two trees in one garden scene with a shared inscription.',
    (55,2): 'Coral. Retained separately as a branching materia medica subject.',
    (91,2): 'Fungi. Retained for the herbal sequence.',
    (102,1): 'First in the record. The inscription below the forked root is at x125–203, y427–473.',
    (102,3): 'Third in the record. The inscription beside the upper plant is at x65–155, y150–205.',
    (119,1): 'Uncertain plant presence. The record allows stones.',
    (119,5): 'Unlisted plant beneath the locust. Provisional reading from detail m873.060ra.jpg (135,362–260,555), including the lighter mirto.',
    (171,4): 'The catalogue questions whether this is a root.',
    (178,3): 'The long curved root spans neighbouring illustrations.',
    (186,1): 'The same label appears on both pictures.',
}
GROUPS = {(31,1),(46,1),(53,2),(78,3),(91,2),(117,2),(117,3)}
UNCERTAIN = {(55,2),(119,1),(171,4)}
# Keep the catalogue spelling of each name, including doubtful identifications.
COMMON = {
    (16,3): 'Birthwort', (83,1): 'Eyebright', (84,1): "Clematis|Sweet-scented Virgin's Bower",
    (96,2): 'oak', (102,4): '', (124,2): 'White horehound|common horehound',
    (145,4): 'Lungwort', (147,3): 'Castor oil tree', (170,1): 'Service tree',
    (178,1): 'Wheat', (187,2): 'possibly Martagon Lily',
    (1,1): '', (1,2): '', (2,5): '', (9,1): 'Larch', (16,2): 'Birthwort',
    (23,1): 'Holly', (29,1): 'mouse-ear hawkweed', (31,1): '',
    (32,1): 'Pomegranate', (32,2): 'Borage', (33,1): 'Parsnip',
    (33,2): 'possibly storax tree', (34,2): 'Cow parsnip|hogweed',
    (35,1): 'Barberry', (37,1): 'Vervain|verbena', (37,2): 'Great water dock|possibly common sorrel',
    (41,2): 'Box|boxwood', (46,1): 'flax dodder', (48,1): 'Centaury',
    (48,2): 'Centaury', (48,3): 'Bastard cinnamon|cassia bark',
    (49,2): 'Pepper|cubebe', (53,2): 'crocus|saffron', (59,2): 'Oak',
    (64,1): 'Great mullein', (74,2): '', (81,2): 'Dwarf elder|elderberry',
    (85,2): 'Valerian|Phu', (90,1): 'possibly deadly nightshade',
    (93,1): 'grain', (95,1): 'Corncockle|campion', (119,1): '', (119,5): '',
    (138,1): 'Corn poppy|red poppy', (154,3): 'possibly related to pea',
    (156,1): '', (156,2): 'Houseleek|Hens and Chicks', (161,3): 'similar to dianthus',
    (162,3): 'Lesser Scabious|Smaller Scabious', (171,4): '',
    (176,3): '', (179,4): 'Lichen', (186,1): 'Possibly Martagon Lily',
}
TAXON = {(1,1): 'Aloe vera', (48,3): '', (74,2): 'possibly Veronica', (83,1): 'Euphrasia',
         (90,1): 'possibly Atropa belladonna', (119,1): '', (179,4): 'Usnea'}
LABEL = {(1,2): 'LIGNUM ALOE', (2,5): 'ASSA FETIDA', (31,1): 'BALSAMUS',
         (98,2): 'GRAN DEO|GRANDEO', (102,4): 'Herba sancte marie (?)',
         (119,1): 'LAPIS INDAICUS|possibly Lapis indicus', (119,5): 'Mirta. i. Mirtus. (?)|mirto (?)',
         (145,4): 'PULMONARIA', (187,2): 'MARTAGON I(D EST)'}

def names(key, line):
    if key in LANDSCAPE:
        return '', '', ''
    before, _, after = line.partition('inscribed ')
    label = LABEL.get(key,after.split(',')[0].removesuffix('.'))
    assert label, (key,line)
    sci = re.search(r'\(\s*([A-Za-z]+ (?:X )?[a-z]+)\)', before)
    taxon = TAXON.get(key,'')
    if sci and key not in TAXON:
        taxon = sci[1]
        if q := re.search('possibly|probably',before):
            taxon = q[0]+' '+taxon
        before = before.replace(sci[0],'').strip()
    common = re.sub(r'^(?:In (?:upper|lower) half, |\d\) )','',before).strip(', ')
    common = re.sub('^(?:plant|tree), ', '', common, flags=re.I)
    common = re.sub(r'\b(?:plants?|tree|vine)\b','',common,flags=re.I).strip(', ')
    common = common.replace(' or ','|')
    return label, COMMON.get(key,common), taxon

def regions(spec):
    if spec[0] in 'xy':
        cuts = [2]+[int(s) for s in spec[1:].split(',') if s]+[98]
        for j,(a,b) in enumerate(zip(cuts,cuts[1:]),1):
            yield j, (a,3,b,96) if spec[0]=='x' else (3,a,97,b)
    else:
        for token in spec.split():
            j, coords = token.split(':')
            yield int(j), tuple(map(int, coords.split(',')))

def position(box,key):
    specific = {
        (1,2): 'stream at right and below', (2,3): 'lower left', (2,5): 'lower right',
        (64,1): 'upper and left', (111,2): 'right with roots below',
        (102,1): 'lower middle', (102,4): 'foot of page',
        (115,2): 'upper middle', (115,3): 'lower middle',
        (134,2): 'second from left', (154,2): 'centre', (160,2): 'second from left',
        (170,2): 'second from left', (170,3): 'third from left',
        (178,1): 'top', (178,2): 'upper middle', (178,3): 'lower middle with root at left',
    }
    if key in specific:
        return specific[key]
    a,b,c,d = box
    v = 'upper' if b+d < 72 else 'lower' if b+d > 128 else 'middle'
    h = 'left' if a+c < 75 else 'right' if a+c > 125 else 'centre'
    if c-a >= 80 and d-b >= 80:
        return 'full page'
    if d-b >= 77:
        return h
    return v if c-a >= 75 else v+' '+h

def write(path,rows,fields):
    with path.open('w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f, fieldnames=fields, delimiter='\t',lineterminator='\n')
        writer.writeheader()
        for row in rows:
            assert not any('\n' in str(value) for value in row.values())
            writer.writerow(row)

def build():
    records = {}
    with REGISTER.open(encoding='utf-8') as f:
        for n,r in enumerate(csv.DictReader(f,delimiter='\t'),2):
            path = US / r['path']
            if path.parent==BASE:
                assert hashlib.sha256(path.read_bytes()).hexdigest()==r['sha256']
                records[path] = (r['url'],f'{REGISTER}#L{n}')
    assert set(BASE.iterdir())==set(records)
    out, audit, seen = [], [], set()
    for i,layout in enumerate((HERE/'layout.txt').read_text().splitlines(),1):
        p,spec=layout.split(' ',1)
        assert i==int(p)
        cat = BASE/f'{i:03}.html'
        source = cat.read_text(encoding='utf-8')
        folio = re.search(r'M.873 fol. (\d+[rv])',source)[1]
        path = BASE / re.search(r'ZOOMIMAGE" content="https?://[^"]+/([^"]+)',source)[1]
        assert path.name==f'm873.{folio.zfill(4)}.jpg'
        detail=sorted(BASE.glob(path.stem+'[a-z].jpg'))
        seen.update([path,*detail])
        with Image.open(path) as im:
            w,h=im.size
        description=html.unescape(re.search(r'<p style="width: 400px;">(.*?)</p>',source,re.S)[1])
        lines=description.split('<br>')
        if i==119:
            lines.append('')
        included={j: [] for j in range(1,len(lines)+1)}
        for part,(j,box) in enumerate(regions(spec),1):
            key=i,j
            line=lines[j-1]
            label,common,taxon=names(key,line)
            status = ('uncertain' if key in UNCERTAIN else 'group' if key in GROUPS or key in LANDSCAPE else 'named')
            ident=f'm873-{i:03}-{part:02}'
            included[j].append(ident)
            # Small overlap to keep root tips and labels near the divisions.
            a,b,c,d=box
            bb=[round(q*size/100) for q,size in zip((max(0,a-2),max(0,b-2),min(100,c+2),min(100,d+2)),(w,h,w,h))]
            assert 0<=bb[0]<bb[2]<=w and 0<=bb[1]<bb[3]<=h
            note=LANDSCAPE.get(key,NOTES.get(key,''))
            if key not in LANDSCAPE and key not in [(1,2),(31,1),(119,5)]:
                note=('Morgan catalogue · '+line+' '+note).strip()
            else:
                note=f'Morgan item {i}. '+note
            out.append(dict(id=ident,book='m873',title='Morgan Library & Museum M.873',
                date='1350–1375',location=f'fol. {folio}, {position(box,key)}',status=status,
                label=label,common=common,taxon=taxon,image=str(path),box=','.join(map(str,bb)),
                original=str(path),url=records[path][0],register=records[path][1],note=note))
        for j,line in enumerate(lines,1):
            audit.append(dict(item=i,folio=folio,subject=j,ids='|'.join(included[j]),
                decision='included' if included[j] else 'scene caption' if i==2 else 'non-botanical',
                catalogue_text=line,record=str(cat),url=records[cat][0],register=records[cat][1],
                photograph=str(path),details='|'.join(x.name for x in detail)))
    assert i==187 and seen==set(BASE.glob('*.jpg'))
    assert len(out) == len({row['id'] for row in out}) == len({row['location'] for row in out}) == 459
    assert {row['item'] for row in audit if row['ids']} == set(range(1,188))
    assert all(row['label'] or row['status']=='group' for row in out)
    write(HERE.with_suffix('.tsv'),out,HEADER)
    write(HERE/'coverage.tsv',audit,list(audit[0]))
    print(len(out),'rows,',len(audit),'audit entries,',len(seen),'images')

if __name__ == '__main__':
    build()

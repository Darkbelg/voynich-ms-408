"""Selected manuscript illustrations in MacKinney, 1965, with page views facing upright."""
from pathlib import Path
from PIL import Image
from io import BytesIO
from subprocess import check_output
import hashlib

BOOKS = {
    'vienna93': ('Vienna, Österreichische Nationalbibliothek, MS 93', '13th century'),
    'munich337': ('Munich, MS 337', '10th century'),
    'chigi158': ('Vatican, Chigi F.VII.158', '15th century'),
    'chigi159': ('Vatican, Chigi Greek F.VII.159', '15th century'),
    'eton204': ('Eton College, MS 204', 'c. 1200'),
    'london197': ('London, BM Prints & Engravings 197.d.2', '1510'),
}
source = Path('analysis/recipe-parallels/women/originals/illustrations.pdf')
directory = Path('analysis/herbal-index/inputs/others/pages')
pages = [221,222,223,241,242,245,248,250]

def render():
    directory.mkdir(exist_ok=True)
    for n in pages:
        data = check_output(['pdftoppm','-scale-to','1300','-f',str(n),'-l',str(n),'-singlefile',str(source)])
        img = Image.open(BytesIO(data))
        if n in [221,241,242,245,250]:
            img = img.transpose(Image.Transpose.ROTATE_270)
        img.save(directory/f'{n}.jpg',quality=92)

if __name__ == '__main__':
    render()

# Each tuple retains MacKinney’s folio notation. Some have no side indicated.
plates = [
    ('munich337','125',221,35,'42–43','centre',(422,372,741,719),'thapsia','','Striped tapering root under a single flower.'),
    ('london197','124',222,38,'44','raised hand',(407,271,514,421),'','','Flowering sprig in a snakebite treatment scene. Post-1500 comparator.'),
    ('vienna93','23v',223,42,'47','upper scene',(487,352,634,604),'artemisia tagantes','','The attendant holds a long sprig by the child.'),
    ('vienna93','23v',223,42,'47','lower margin, centre',(390,804,510,1081),'','','Separate tall flowering stem. Association with the plant above unclear.'),
    ('vienna93','23v',223,42,'47','lower margin, right',(621,783,714,910),'','','Fine sprig held by a seated figure. MacKinney assigns the marginal sketches to later hands.'),
    ('chigi159','236v',241,18,'25–26','illustrator’s panel',(165,427,292,574),'mandragora','mandrake','Small plant being painted, with two hanging roots.'),
    ('chigi159','236v',241,18,'25–26','standing figure’s hands',(323,379,397,519),'mandragora','mandrake','MacKinney describes the specimen held up as a model. Very dark against the clothing.','uncertain'),
    ('chigi158','88v',241,19,'26–27','left',(700,91,1015,852),'terbentina','turpentine tree','Tall branching tree beside a collector and keg.'),
    ('chigi158','88v',241,19,'26–27','upper right',(1019,88,1158,235),'testiculus canis','','Two dark leaves above two pale ovals.'),
    ('chigi158','88v',241,19,'26–27','right',(876,316,1214,748),'tetrait|herba judaica','','Flowering shrub over a tortoise. Second name attributed to Avicenna.'),
    ('eton204','1v',242,20,'28','background',(174,55,604,400),'','','Long blade-like leaves behind the gatherers. MacKinney compares a palm.'),
    ('eton204','1v',242,20,'28','lower left',(311,453,411,640),'','','Rooted plant in the older man’s hand. The text concerns betony but MacKinney questions the visual identification.'),
    ('eton204','1v',242,20,'28','lower centre',(393,443,506,594),'','','Second plant held by the youth. The species is unclear.'),

    ('vienna93','21v',245,26,'37','lower plant',(184,451,576,831),'botracion statice','','MacKinney expressly distinguishes this plant from scelerata, illustrated on the preceding page.'),
    ('vienna93','93v',245,27,'38','lower scene',(1040,479,1119,627),'puleium','pennyroyal','Two flower spikes in an assistant’s hand.'),
    ('munich337','127',248,36,'43','centre',(76,32,767,474),'elleborus niger','black hellebore','Three star-like clusters above a branching root.'),
    ('munich337','86',248,37,'43–44','left',(129,645,492,1158),'ligusticum','','Three round terminal heads and a long tapering root.'),
    ('vienna93','72v',250,39,'44–45','upper scene',(292,42,472,246),'','peony','Dark sprig around the neck.'),
    ('vienna93','72v',250,39,'44–45','lower scene',(371,567,523,692),'','peony?','Later sketch. MacKinney describes a second sprig in the seated figure’s hand, hard to separate from the figure.','uncertain'),
    ('vienna93','83',250,41,'46','upper right',(1115,166,1212,291),'gladiola','','Fine sprig near the goat, identified by MacKinney.'),
]

def append(rows, record):
    url,register,_,digest = record
    assert hashlib.sha256(source.read_bytes()).hexdigest() == digest
    render()
    seen = []
    for book, folio, n, figure, ref, pos, box, label, common, note, *uncertain in plates:
        image = directory/f'{n}.jpg'
        with Image.open(image) as im:
            x,y,X,Y = box
            assert 0 <= x < X <= im.width and 0 <= y < Y <= im.height
        title,date = BOOKS[book]
        seen.append(figure)
        rows.append(dict(id=f'{book}-fig{figure:03}-{seen.count(figure):02}',book=book,title=title,date=date,
            location=f'f. {folio} · fig. {figure} · {pos}',status=uncertain[0] if uncertain else ('named' if label or common else 'unnamed'),
            label=label,common=common,taxon='',image=str(image),box=','.join(map(str,box)),
            original=f'{source}#page={n}',url=f'{url}#page={n}',register=register,
            note=f'MacKinney, pp. {ref}, fig. {figure}. {note}'))


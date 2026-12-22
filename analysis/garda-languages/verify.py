"""Cross-check all references offline. Use --register once when cataloguing additions."""
import csv, hashlib, os, re, sys, subprocess
from pathlib import Path
from urllib.parse import unquote
from PIL import Image

os.chdir(Path(__file__).parent)
def digest(p):
    with open(p,'rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()
def rows(file):
    return list(csv.DictReader(open(file), delimiter='\t' if file.endswith('.tsv') else ','))
added=[]
def reg(p,url,who,version,date='2026-12-19',sha=None,notes=''):
    p=Path(p)
    value=digest(p)
    if sha: assert value==sha,p
    added.append([str(p),url,who,version,date,value,notes])
for row in rows('books/sources.csv'):
    f=Path(row['file'])
    p=Path('books')/f.with_name(f.stem+'-full.jpg')
    if p.is_file():
        with Image.open(p) as im: size=im.size
        reg(p,re.sub(r'/full/[^/]+/0/', '/full/full/0/',row['original']),'British Library',row['shelfmark']+' '+row['location'],notes='IIIF full request. Returned %s by %s.'%size)
reg('books/originals/capelvenere.htm','https://tlio.ovi.cnr.it/voci/008247.htm','Milena Piermaria / OVI CNR','TLIO Capelvènere, 23 July 2009, §1 ex. 4–5')
reg('books/originals/maggio.htm','https://tlio.ovi.cnr.it/voci/044559.htm','Marco Maggiore / OVI CNR','TLIO Maggio (1), 16 January 2019, §0.1 and §1 ex. 13, 25, 33')
added.append(['','https://iris.cnr.it/retrieve/21577f83-91b6-4abb-b57d-0ff7f2efc99d/prod_324017-doc_98122.pdf','CNR','2014 collection, alternative','2026-12-19','','HTTP 403. Full live dictionary entry saved separately.'])
for r in rows('../star-pages/sources.csv'):
    if int(r['scan']) in {127,128,129,130,148,206}:
        reg(r['local_path'],r['original'],r['source'],r['image_id'],r['retrieval'],r['sha256'],'Existing TIFF. Review '+r['reviewed'])
for r in rows('../route-hands/language/sources.csv'):
    if r['local'].endswith(('writing.html','page_131b.html','131b_o.jpg')):
        reg(Path('../route-hands/language')/r['local'],r['original'],r['author'],r['version'],r['retrieval_date'],r['sha256'])
for r in rows('../route-hands/pages.csv'):
    if r['local'].endswith('131b_o_small.png'):
        reg(Path('../route-hands')/r['local'],r['original'],r['source'],'Michael of Rhodes 131b, illustration',r['downloaded'],r['sha256_or_error'])
for r in rows('../medieval-reference/cases/german/sources.tsv'):
    if r['path'].endswith(('17r.jpg','zimmermann010.jpg','zimmermann011.jpg')) and r['path'].split('/')[-1] in ('17r.jpg','zimmermann010.jpg','zimmermann011.jpg'):
        reg(Path('../medieval-reference/cases/german')/r['path'],r['url'],r['institution'],r['version'],r['retrieved'],r['sha256'])
reg('../route-hands/north/full.xml','https://www.thedigitalwalters.org/Data/WaltersManuscripts/ManuscriptDescriptions/W262_tei.xml','Walters Art Museum','W.262 TEI P5','2026-12-17','4fbbd03eb9e8b365c3294cd2150c05413bff8275818c86c6996ffc955152d4dd')
for r in rows('../bouchard-overlap/sources.csv'):
    if r['local_path'].endswith('/carrara/LECTURE.md'):
        reg(Path('../bouchard-overlap')/r['local_path'],r['original_url'],r['publisher'],r['commit'],r['retrieval_date'],r['sha256'])
if '--register' in sys.argv:
    with open('sources.csv','w') as stream:
        writer=csv.writer(stream)
        writer.writerow(['file','url','creator_or_provider','version','retrieved_UTC','sha256','notes'])
        writer.writerows(added)
else:
    assert added==list(csv.reader(open('sources.csv')))[1:]
report=[]
registered=set()
for table in ['books/sources.csv','books/amiens.csv','north/sources.csv','south/sources.csv','sources.csv']:
    n=miss=0
    for r in rows(table):
        if not re.fullmatch('[a-f0-9]{64}',r['sha256']):
            miss+=1
            continue
        p=Path(table).parent/r['file']
        assert r['sha256']==digest(p),p
        registered.add(p.resolve())
        n+=1
    report.append(f'{table} — {n} local hashes verified, {miss} unsaved entries including alternative links.')
for p in Path('.').glob('*/originals/**/*'):
    if p.is_file(): assert p.resolve() in registered,p
links=0
for f in Path('.').rglob('*.md'):
    for path in re.findall(r'\]\(([^)]+)\)',f.read_text()):
        if path.startswith(('http:','https:','#')):continue
        p=f.parent/unquote(path.split('#')[0])
        assert p.is_file() or p.name=='verification.txt',(f,p)
        links+=1
report.append(f'{links} local Markdown links checked. Every file inside originals is in a register.')
for f in Path('details').glob('*.png'):
    with Image.open(f) as im: im.verify()
report.append(f'{len(list(Path("details").glob("*.png")))} image details checked. Rectangles are in regions.sh.')
Path('verification.txt').write_text('\n'.join(report)+'\n')
print('\n'.join(report))

"""Collect cited local inputs, verify hashes where catalogued, and check relative references."""
from pathlib import Path
import csv, hashlib, re, os
from urllib.parse import unquote
def rows(f):
    with open(f,newline='') as h: return list(csv.DictReader(h))
def path(p):
    return os.path.relpath(os.path.normpath(p))
meta={}
wanted=set()
def ingest(file,fields):
    for r in rows(file):
        name,url,who,date,version,sha=[r[k] for k in fields.split()]
        meta[path(Path(file).parent/name)]=[url,who,date,version,sha,'']
ingest('../references/sources.csv','local_path original_url publisher local_access_existing_copy commit sha256')
ingest('../../bouchard-overlap/sources.csv','local_path original_url publisher retrieval_date commit sha256')
ingest('../../bystroushaak/sources.csv','file url creator_or_host retrieved version_or_post_id sha256')
ingest('../03-plants/sources.csv','path url author_or_institution retrieval_date version sha256')
for r in rows('../../../index.csv'):
    f='../../../'+r['file']
    meta[f]=[r['yale_original_url'],'Yale University Library, Beinecke MS 408','unknown',r['image_id'],r['sha256'],'Existing TIFF. See index for dimensions and folio.']
    if int(r['order']) in {int(x['scan']) for x in rows('rings.csv')+rows('bands.csv')}: wanted.add(f)
for r in rows('../../../multispectral/lazarus.csv'):
    if r['folio']=='f1r' and r['group']=='processed':
        meta['../../../multispectral/f1r/processed/'+r['file']]=[r['original'],'The Lazarus Project and RIT, MS 408','2026-12-17',r['archive'],r['sha256'],'Processed image']
davis='../../../multispectral/references/davis-2024/'
r=rows(davis+'sources.csv')[0]
meta[davis+'original.html']=[r['url'],r['author'],r['retrieved'],'2024-09-08',r['sha256'],'Original']
meta[davis+'index.html']=[r['url'],r['author'],r['retrieved'],'2024-09-08','','Local offline rendering. Original stored separately.']
wanted.add(davis+'original.html')
for file in sorted(Path('.').rglob('*.md')):
    for link in re.findall(r'\]\(([^)]+)\)',file.read_text()):
        if link.startswith(('https://','http://','#')):continue
        f=path(file.parent/unquote(link.split('#')[0]))
        if f=='sources.csv':continue
        assert Path(f).is_file(),(file,f)
        if f.startswith('..'):wanted.add(f)
ss=rows('strategies.csv')
assert list(ss[0])=='id proposal prior change target test failure source location url'.split()
assert len(set(x['id'] for x in ss))==len(ss)==19
for row in ss:
    assert all(row.values()) and Path(row['source']).is_file()
    if row['source'].startswith('..'): wanted.add(row['source'])
for n in ('01-attempts','02-assumptions','03-plants'):
    wanted.add('../'+n+'/sources.csv')
wanted.update(['../../../AGENTS.md','../reassign.csv','../03-plants/recurrence.py','../03-plants/recurrence.csv','../02-assumptions/aligned.csv','../references/README.md','../../sky/prepare.py','../../sky/ink-a.md','../../sky/ink-b.md','../../sky/design.md','../../sky/count-test.md','../../reconstruction/09-pictures/report.md','../../historical-controls/report.md','../../plant-precedents/jon/record/tools/s128_p72_label_partner.py'])
for i in rows('../references/headings.csv'):
    if i['id'] in 'P40 S8 S11 S36 S45 S52 S58 S69 S70 S71 S111 S113 S130 S153 S157 S158'.split():
        wanted.add(path(Path('../references')/i['source']))
root='../../bouchard-overlap/originals/research/'
for p in ['2026-11-18-paires-ingredients/rangees/rangees.tsv','2026-11-18-paires-ingredients/rangees/pots_elargis.tsv','2026-11-18-paires-ingredients/rangees/photos.tsv','2026-12-15-le-debut-du-cercle/PHOTOS.md','2026-11-18-secteurs-rouges/temoin/NOTICE.md']:
    wanted.add(root+p)
with open('sources.csv','w',newline='') as out:
    w=csv.writer(out)
    w.writerow(['path','url','author_institution','retrieved','version','sha256','local_access','notes'])
    for f in sorted(wanted):
        url,who,date,version,expected,note=meta.get(f,['','MS 408 project','local','2026-12-17 snapshot','','Internal work. See cited file for underlying sources.'])
        digest=hashlib.sha256(Path(f).read_bytes()).hexdigest()
        assert not expected or expected==digest,f
        if 'EXPERIMENTY_do_' in f: date='2026-12-17';note='Archive extraction. Retrieval date of code.tar.gz at this commit in analysis/bystroushaak/sources.csv.'
        if '/handoff/sources/' in f: note='Original retrieval unknown. Identical copy in Bouchard archive retrieved 2026-12-17.'
        if f.endswith('poids.csv'):note='Normalized observations only. Penn and Heidelberg images omitted from original repository. See METHODS.md.'
        if f.endswith('chantilly-14v-lectures.jpg'):note='Chantilly, Bibliothèque du château MS 65 f14v. Montage only. Canvas https://bvmm.irht.cnrs.fr/iiif/22470/canvas/canvas-2045982'
        if f.endswith('FINDINGS.md'):note='Archive extract. See analysis/plant-precedents/sources.csv.'
        w.writerow([f,url,who,date,version,digest,'2026-12-17',note])
print(len(ss),'strategies,',len(wanted),'source files, local paths and catalogued hashes OK')

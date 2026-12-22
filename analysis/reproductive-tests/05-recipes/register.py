from pathlib import Path
from hashlib import sha256
import json,csv
from download import images
from PIL import Image
out=[]
def add(p,url,by,version,date='2026-12-18',digest=None):
    f=Path(p)
    assert f.is_file(),f
    h=sha256(f.read_bytes()).hexdigest()
    if digest:assert digest==h,f
    out.append([str(f),url,by,version,date,h])
for suffix in ['.pdf','_djvu.txt']:
    n='leechdomswortcun01cock'+suffix
    add('originals/'+n,'https://archive.org/download/leechdomswortcun01cock/'+n,'T. O. Cockayne / Internet Archive','Leechdoms I (1864), title PDF 17, pp. 70–71, 266–267')
add('originals/thung.html','https://historicdictionary.com/word/thung-old-english','Historic Dictionary / Bosworth and Toller','þung, historical dictionary entries')
add('originals/vitellius.html','https://searcharchives.bl.uk/catalog/040-001103004','British Library','Cotton Vitellius C III, catalogue description ff.11–85')
add('originals/pal.html','https://digi.ub.uni-heidelberg.de/diglit/bav_pal_lat_1304','UB Heidelberg','Bot challenge only. Used Vatican instead.')
add('originals/iiif.html','https://iiif.io/api/image/2.1/','IIIF Consortium','Image API 2.1, download format only')
vit=json.load(open('originals/vit.json'))
add('originals/vit.json',vit['id'],'British Library','Cotton Vitellius C III manifest')
for p,url in images():
    if '/vit/' in p:
        c=vit['items'][int(Path(p).stem)-1]
        b=c['items'][0]['items'][0]['body']
        with Image.open(p) as im:
            actual=im.size
            assert max(abs(im.width-b['width']),abs(im.height-b['height']))<=1, (p,actual)
        add(p,url,'British Library','Cotton Vitellius C III '+c['label']['en'][0]+f' actual {actual}')
    elif 'blthumb' in p:add(p,url,'British Library','Catalogue thumbnail')
    else:add(p,url,'IIIF Consortium','Image API 2.1 illustration')
v=json.load(open('originals/vatican.json'))
add('originals/vatican.json',v['@id'],'Biblioteca Apostolica Vaticana','Pal.lat.1304 manifest')
for c in v['sequences'][0]['canvases'][84:112]:
    p='originals/pal/'+c['label']+'.jpg'
    with Image.open(p) as im:assert im.size==(c['width'],c['height'])
    add(p,c['images'][0]['resource']['service']['@id']+'/full/full/0/default.jpg','Biblioteca Apostolica Vaticana','Pal.lat.1304 f.'+c['label'])
for r in csv.DictReader(open('../../plant-label-index/sources.csv')):
    if '/images/' in r['file'] and int(Path(r['file']).name[:3]) in [4,13,57,74,82,161,162,163,164,175,176,177,178,179,180,181,182]:
        add('../'+r['file'],r['url'],r['author'],r['version'],r['retrieved'],r['sha256'])
for r in csv.DictReader(open('../../figures/fertility/comparison/sources.csv')):
    if r['file'] in ('originals/green.pdf','originals/toxic.pdf'):
        add('../../figures/fertility/comparison/'+r['file'],r['url'],r['creator'],r['version'],r['retrieved'],r['sha256'])
for r in csv.DictReader(open('../01-plants/hazards/sources.csv')):
    if r['path'].endswith('.html'):
        add('../01-plants/hazards/'+r['path'],r['url'],r['creator'],r['version']+' '+r['locator_notes'],r['retrieved'],r['sha256'])
for r in csv.DictReader(open('../../bouchard-overlap/sources.csv')):
    if r['local_path'].endswith('/16-feuillets-et-recettes.md'):
        add('../../bouchard-overlap/'+r['local_path'],r['original_url'],r['publisher'],r['commit'],r['retrieval_date'],r['sha256'])
for p in ['../../../Historical plant matches.csv','../../../index.csv','../../../HANDOFF.md','../../../handoff/02-green-and-medicine.md','../../plant-label-index/counts.txt','../../figures/fertility/comparison/report.md']:
    add(p,'','MS 408 project','Local input, snapshot date')
for r in csv.DictReader(open('second/sources.tsv'),delimiter='\t'):
    add('second/'+r['file'],r['url'],r['source'],r['version_or_folio'],r['retrieved'],r['sha256'])
with open('sources.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['path','url','creator','version_or_location','retrieved','sha256']);w.writerows(out)
print(len(out),'registered files,',sum('/images/' in r[0] for r in out),'Yale scans')

"""Generate and validate the 23 Dec 2026 archive ledger."""
from pathlib import Path
import csv, json, hashlib, re
from PIL import Image
from catalogue import pictures
sources={}
library='Bayerische Staatsbibliothek, München'
juste='David Juste, CNRS éditions / Persée'
def add(filename,url,author,version):
    sources[filename]=(url,author,version)
add('clm.json','https://api.digitale-sammlungen.de/iiif/presentation/v2/bsb00046291/manifest',library,'Clm 14504, IIIF Presentation v2')
dimensions={}
for i,page in enumerate(json.load(open('originals/clm.json'))['sequences'][0]['canvases'],1):
    dimensions[f'clm{i:04d}.jpg']=(page['width'],page['height'])
    add(f'clm{i:04d}.jpg',page['images'][0]['resource']['@id'],library,'Clm 14504, IIIF v2 '+page['label'])
for n in (977,978):
    add(f'juste{n}.html',f'https://www.persee.fr/doc/dirht_0073-8212_2011_cat_81_1_{n}',juste,'CCAL I (2011) '+('book' if n==977 else 'plates'))
add('justeT1-134.html','https://www.persee.fr/doc/page/dirht_0073-8212_2011_cat_81_1_977/dirht_0073-8212_2011_cat_81_1_T1_0134_0000',juste,'CCAL I (2011) p. 134 HTML fragment')
for filename,url in pictures():
    add(filename,url,juste,'CCAL I (2011) '+('p.' if 'T1' in filename else 'plate')+' '+str(int(filename[-7:-4])))
assert len(sources)==1+845+3+232+12
missing=[]
orphans={f.name for f in Path('originals').iterdir()}-set(sources)
assert not orphans,orphans
with open('sources.tsv','w') as f:
    writer=csv.writer(f,delimiter='\t',lineterminator='\n')
    writer.writerow(['file','url','author_institution','version_or_location','retrieved','sha256'])
    for filename,(url,author,version) in sources.items():
        p=Path('originals',filename)
        if not p.exists():
            missing.append(filename)
            writer.writerow(['',url,author,version,'','pending'])
            continue
        data=p.read_bytes()
        if filename.endswith('.jpg'):
            assert data.endswith(b'\xff\xd9'),filename
            with Image.open(p) as im:
                if filename in dimensions:
                    assert im.size==dimensions[filename],(filename,im.size,dimensions[filename])
                im.verify()
        writer.writerow([str(p),url,author,version,'2026-12-23',hashlib.sha256(data).hexdigest()])
for link in re.findall(r'\]\(([^)#]+)',Path('README.md').read_text()):
    if not link.startswith('https://'): assert Path(link).exists(),link
print(f'{len(sources)-len(missing)} archived files, {len(missing)} missing. All local links verified.',missing[:12])

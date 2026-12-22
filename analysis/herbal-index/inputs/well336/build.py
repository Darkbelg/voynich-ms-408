"""Rebuild the MS.336 herbal index from the locally archived PDF and hand readings."""
import csv
import hashlib
import json
from pathlib import Path
import subprocess
from PIL import Image

here = Path('analysis/herbal-index/inputs/well336')
source = Path('analysis/medieval-reference/cases/italian')
register = source / 'sources.tsv'
files = list(csv.DictReader(register.open(),delimiter='\t'))
manifest, doc = files[2:4]
for record in (manifest, doc):
    assert hashlib.sha256((source / record['path']).read_bytes()).hexdigest()==record['sha256']
pdf = source / doc['path']
canvases = json.loads((source / manifest['path']).read_text())['sequences'][0]['canvases']
pages = here / 'pages'
pages.mkdir(exist_ok=True)
if not (pages/'cover.jpg').exists():
    subprocess.run(['pdftoppm','-f','1','-l','1','-scale-to','1024','-singlefile','-jpeg',pdf,pages/'cover'],check=True)
if not all((pages/f'scan-{i:03}.jpg').exists() for i in range(len(canvases))):
    subprocess.run(['pdfimages','-f','2','-j',pdf,pages/'scan'],check=True)
assert len(canvases)==220 and len(list(pages.glob('*.jpg')))==221

def read(name, maxsplit=-1):
    out={}
    for line in (here/name).read_text().splitlines():
        p,*data=line.split(maxsplit=maxsplit)
        assert int(p) not in out
        out[int(p)]=data
    return out

boxes=read('boxes.txt')
labels=read('readings.txt',2)
omit={
    1:'PDF title sheet',
    2:'Front cover',
    3:'Pastedown with bookplate and typewritten note',
    4:'Front flyleaf',
    5:'Front flyleaf',
    68:'Vessel with entry for barley water, no plant depicted',
    69:'Patient in bed and figure with bowl, no plant depicted',
    194:'Two women preparing formentini, no plant depicted',
    212:'Rear flyleaf',
    213:'Rear flyleaf',
    214:'Pastedown',
    215:'Back cover',
    216:'Spine',
    217:'Edge',
    218:'Edge',
    219:'Edge',
    220:'Cover with scale',
    221:'Repeat photograph of 56r (PDF p. 116) with scale',
}
assert set(boxes)==set(labels)==set(range(1,222))-set(omit)
refs={
    6:'Side and root labels, then opening. See analysis/medieval-reference/cases/italian/lines.tsv lines 13–14 and 2.',
    7:'Label below root. See analysis/medieval-reference/cases/italian/lines.tsv line 21.',
    8:'Heading under ground. See analysis/medieval-reference/cases/italian/excluded-2r.tsv line 2. Different hand possible.',
    26:'Caption below horizontal base. Also recorded in analysis/rescan/readers/otherbooks.md line 7.',
    49:'Caption below root, then opening. Also see analysis/rescan/readers/otherbooks.md line 13.',
}
notes={
    15:'Bursa pastoris stands in darker lettering amid faded text. The gloss applies to this annotation alone.',
    16:'Only part of the name is readable. Faint line below root.',
    18:'Hanging bundle of thin strands.',
    28:'Green dots in a pool form one illustration.',
    29:'Four small sprays on a stone form one illustration.',
    39:'Growth on a red wall.',
    52:'Bursa pastoris opens the entry. Compare the darker annotation on PDF p. 15.',
    71:'Dark four-legged base.',
    91:'Two rooted rosettes connected by a runner.',
    93:'Several small plants growing inside a well form one illustration.',
    112:'Spotted stem with a toothed animal at its base.',
    116:'Repeat scan with scale on PDF p. 221.',
    163:'Stand of shrubs under one verse.',
    177:'Dark staining obscures much of the opening.',
    181:'Only part of the name is readable.',
    200:'The opening names rice. The picture shows four upright ears.',
    203:'Rows of stems with green heads.',
    205:'Six stems with curved heads.',
}
gloss={p:g for p,(g,) in read('glosses.txt',1).items()}
assert gloss.keys() <= labels.keys()
kinds={'H':'Entry opening','V':'Verse opening','L':'Picture caption','B':'Caption and entry'}
fields='id book title date location status label common taxon image box original url register note'.split()
audit=[]
rows=[]
for p in range(1,222):
    path=pages/('cover.jpg' if p==1 else f'scan-{p-2:03}.jpg')
    folio=canvases[p-2]['label'] if p>1 else '-'
    with Image.open(path) as im:
        w,h=im.size
        im.verify()
    uid=''
    if p in labels:
        assert folio!='-' and h==1024
        uid=f'well336-{p:03}'
        kind,label=labels[p]
        left,top,right,bottom=[round(int(n)*h/287) for n in boxes[p]]
        left,top,right,bottom = max(0,left-14), max(0,top-12), min(right+14,w), min(bottom+12,h)
        assert 0<=left<right<=w and 0<=top<bottom<=h
        box=','.join(map(str,(left,top,right,bottom)))
        note=refs[p] if p in refs else kinds[kind]+', working reading.'
        if '?' in label:
            note+=' Tentative spelling or reading.'
        if p in notes:
            note+=' '+notes[p]
        elif p in {195,196,197,200,201,202}:
            note+=' Multiple stalks form a single grain illustration.'
        if p in gloss and p not in (6,7,8,26):
            note+=' English gloss of the historical name only.'
        row=[uid,'well336','Wellcome Collection MS.336','Late 15th century',
             f'f. {folio} · PDF p. {p}','named',label,gloss.get(p,''),'',path,box,
             f'{pdf}#page={p}',f"{doc['url']}#page={p}",f'{register}#L5',note]
        assert len(row)==len(fields)
        rows.append(dict(zip(fields,row)))
    audit.append((p,p-1 if p>1 else '',folio,path.name,w,h,uid,omit.get(p,'One plant illustration')))
with (here/'coverage.tsv').open('w',newline='') as f:
    writer=csv.writer(f,delimiter='\t',lineterminator='\n')
    writer.writerow('pdf_page canvas folio image width height row observation'.split())
    writer.writerows(audit)
with here.with_suffix('.tsv').open('w',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
print(len(audit),'pages,',len(rows),'plant pictures,',sum('?' in row['label'] for row in rows),'readings flagged with ?')

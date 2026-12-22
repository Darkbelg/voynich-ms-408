"""Generate an offline finding aid and compare files against the archive digests."""
from pathlib import Path
import csv
import hashlib
import os
import re
from datetime import datetime

base=Path(__file__).resolve().parent
archive=base.parent
root=base.parents[2]
def records(p):
    with p.open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))

sources=[]
def add(path,url,author,version,location,expected,date='2026-12-17',basis='archive log'):
    local=os.path.relpath(path,base)
    checksum=hashlib.sha256(path.read_bytes()).hexdigest()
    assert checksum == expected, local
    sources.append(dict(local=local,original=url,author=author,version=version,
                        retrieval_date=date,basis=basis,locator=location,sha256=checksum))

def archived(path,url,author,version,location,digest):
    add(path,url,author,version,location,digest,basis='date of local copy, no separate HTTP log')

index={r['file']:r for r in records(root/'index.csv')}
labels=records(archive/'labels.csv')
for r in labels:
    assert r['sha256']==index[r['file']]['sha256'] and r['Yale']==index[r['file']]['yale_original_url']
for i,r in enumerate(records(base/'windows.csv')[:4]):
    y=index[r['file_from_project']]
    archived(root/y['file'],y['yale_original_url'],'Yale University Library, Beinecke MS 408',y['image_id'],
             'f'+y['yale_label']+' lines 1–'+str((54,44,37,47)[i])+', top 605 rows, see windows.csv and details.csv',y['sha256'])
for file in sorted({r['file'] for r in labels}):
    y=index[file]
    loc=' · '.join('f'+r['folio']+' card '+r['card']+' '+','.join(r[k] for k in ('x0','y0','x1','y1')) for r in labels if r['file']==file)
    archived(root/file,y['yale_original_url'],'Yale University Library, Beinecke MS 408',y['image_id'],loc,y['sha256'])
for file,author,version,loc,digest in [
 ('ZL3b-n.txt','René Zandbergen and Gabriel Landini','ZL 3b 2025-05-13',
  'f103r 6672–6760, f104v 6925–6992, f105r 7001–7055, f106v 7211–7284','bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc'),
 ('IT2a-n.txt','Takeshi Takahashi','IT 2a 2023-02-02, modified 2025-06-25',
  'f103r 4340–4393, f104v 4488–4531, f105r 4533–4569, f106v 4657–4703','7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5')]:
    archived(root/'handoff/sources'/file,'https://www.voynich.nu/data/'+file,author,version,loc,digest)
logs={r['local']:r for manifest in ('voyages','pages','zandbergen') for r in records(archive/(manifest+'.csv'))}
def logged(local,loc,version='no release stated'):
    r=logs[local]
    add(archive/local,r['original'],r['source'],version,loc,r['sha256_or_error'],r['downloaded'])
logged('sources/writing.html','Month names, id zodiac, lines 744–803')
for p in ('90-2b','91-2a','91-2b','92a','92b','93a','93b','131b','112a','118a','120a','125b','135b','192b'):
    article='sources/michael/page_'+p+'.html'
    html=(archive/article).read_text()
    txt=re.search('<p id="italian">(.*?)</p>',html,re.S)
    loc='p. '+p+' Italian, lines 89–'+str(1+html.count('\n',0,txt.end()))
    logged(article,loc+(', description 81, month sequence 91 and 98' if p=='131b' else ''))
    image='sources/michael/images/'+('0' if p.startswith('9') else '')+p.replace('-','_')+'_o.jpg'
    logged(image,'p. '+p+(' header 70,65,674,110' if p=='131b' else ' original full page'))
north=archive/'north'
sums={line.split()[1]:line.split()[0] for line in (north/'SHA256SUMS').read_text().splitlines()}
prefix='https://www.thedigitalwalters.org/Data/WaltersManuscripts/'
add(north/'full.xml',prefix+'ManuscriptDescriptions/W262_tei.xml','Walters Art Museum','TEI P5 5.0',
    'W.262 n636.003494, n636.003506, n636.003657, n636.003659',sums['full.xml'],basis='north notes')
for m in range(1,13):
    p=f'sap/W262_{2*m+3:06}_sap.jpg'
    add(north/p,prefix+'W262/data/W.262/'+p,'Walters Art Museum','W.262 SAP',
        'f'+str(m)+'r, heading 340,280,860,380',sums[p],basis='north notes')
assert hashlib.sha256((north/'check.png').read_bytes()).hexdigest()==sums['check.png']
with (base/'sources.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=sources[0])
    w.writeheader()
    w.writerows(sources)
with (base/'sources.md').open('w') as f:
    print('''# Offline sources · 17 December 2026

All originals were already in this project. New windows and numerical extracts are derivatives. Each link below pairs an offline file with its source. [Full SHA-256, attribution, version and retrieval records](sources.csv). Coordinates are x0, y0, x1, y1 from top left, with end points excluded. File line numbers are one-based.

The Yale and IVTFF date is the date of the archived copies on this machine, also the project handoff date. A separate network receipt was unavailable. The remaining dates come from [voyages](../voyages.csv), [image list](../pages.csv), [Zandbergen list](../zandbergen.csv) and [Walters notes](../north/notes.md). The [Yale index](../../../index.csv), the two expected hashes in [compare.py](../../aiin/compare.py) lines 41–42 and [Walters digest file](../north/SHA256SUMS) supplied the other checksums. No further web retrieval. The museum viewer HTML preserves the text and the archive keeps full-page pictures separately. Live navigation, site styles and tracking scripts are unnecessary and are not mirrored here. The original source documents are unaltered.

| Offline file and original | Source | Location |
|---|---|---|''',file=f)
    for r in sources:
        name=Path(r['local']).name
        print(f"| [{name}]({r['local']}) · [original]({r['original']}) | {r['author']} | {r['locator']} |",file=f)
    print('''
## Other project material

The [numbered sheet](../blind/fragments.png) and [coordinate key](../labels.csv) were supplied for this experiment. [Construction](../labels.py) uses the [centre positions](../centers.py). [Calendar strips](../north/check.png) are covered by the Walters digest file. The earlier [first](../readings/mixed1.md), [second](../readings/mixed2.md) and [third](../readings/mixed3.md) notes are local research records. They were used only after the new reading was frozen. Their disagreements are discussed in [the calendar comparison](months.md).''',file=f)
print(len(sources),'original files matched recorded checksums')

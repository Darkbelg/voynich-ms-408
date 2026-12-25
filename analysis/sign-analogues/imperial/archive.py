"""Catalogue and facsimiles. Use --fetch to fill the rest of the two published volumes."""
import csv, json, hashlib, sys, concurrent.futures, time, urllib.request
from pathlib import Path
from PIL import Image
folder = Path(__file__).parent
src = folder/'originals'
bsb = 'Bayerische Staatsbibliothek'
eds = 'H. von Sybel and Th. von Sickel (eds.), '+bsb
sources = [('catalogue.html','https://www.digitale-sammlungen.de/de/urkunden-ab-1400',bsb,'MDZ Urkunden ab 1400')]
for file in sorted(src.glob('bsb*.json')):
    d=json.loads(file.read_text())
    base=d['label']+', '+d['navDate'][:4]
    sources.append((file.name,d['@id'],eds,base+' IIIF v2'))
    for i,canvas in enumerate(d['sequences'][0]['canvases'],1):
        wire=canvas['images'][0]['resource']['@id']
        assert wire.startswith('https://api.digitale-sammlungen.de/iiif/image/v2/'+file.stem+'_')
        sources.append((file.stem+f'_{i:05d}.jpg',wire,eds,base+f' scan {i}'))

def fetch(entry):
    filename,url,*other=entry
    path=src/filename
    if path.exists(): return
    for wait in [1,3,7]:
        try:
            with urllib.request.urlopen(url,timeout=60) as r:
                body=r.read()
                if body[:2]==b'\xff\xd8' and body[-2:]==b'\xff\xd9':
                    path.write_bytes(body)
                    return
        except OSError:
            pass
        time.sleep(wait)
    print(filename, 'unavailable', flush=True)

if '--fetch' in sys.argv:
    with concurrent.futures.ThreadPoolExecutor(5) as pool:
        list(pool.map(fetch,sources))
with (folder/'sources.tsv').open('w',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['file','url','institution_or_author','version','retrieved','sha256'])
    for filename,url,a,v in sources:
        file=src/filename
        if file.exists() and file.suffix=='.jpg':
            with Image.open(file) as im: im.verify()
        w.writerow(['originals/'+filename,url,a,v,'2026-12-23',
                    hashlib.sha256(file.read_bytes()).hexdigest() if file.exists() else 'missing'])
print(sum((src/s[0]).exists() for s in sources),'of',len(sources),'files saved')

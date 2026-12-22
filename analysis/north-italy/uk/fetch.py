"""Save one complete scan series from a local Wellcome IIIF manifest."""
import json, csv, hashlib, time, io, requests, sys, datetime
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
root=Path(__file__).parent
ms=sys.argv[1]
manifest=json.loads((root/'originals'/f'{ms}.json').read_bytes())
canvases=manifest['sequences'][0]['canvases']
out=root/'originals'/ms
out.mkdir(exist_ok=True)
def fetch(index):
    i=index+1
    c=canvases[index]
    service=c['images'][0]['resource']['service']['@id']
    assert service.startswith('https://iiif.wellcomecollection.org/image/')
    size='full' if i in (164,165,192,196,212) else '1800,'
    url=f'{service}/full/{size}/0/default.jpg'
    path=out/f'{i:04d}.jpg'
    for attempt in range(4):
        try:
            if path.exists():
                body=path.read_bytes()
            else:
                r=requests.get(url,timeout=50)
                r.raise_for_status()
                body=r.content
            with Image.open(io.BytesIO(body)) as im:
                w,h=im.size
                assert im.format=='JPEG' and w==(c['width'] if size=='full' else 1800)
                im.verify()
            if not path.exists():path.write_bytes(body)
            return [str(path.relative_to(root)),url,'Wellcome Collection',datetime.datetime.fromtimestamp(path.stat().st_mtime,datetime.timezone.utc).date(),f'IIIF Image API 2, {w}×{h}, canvas {i} ({c["label"]})',hashlib.sha256(body).hexdigest()]
        except Exception as e:
            print(i,attempt,str(e),flush=True)
            time.sleep(2**attempt)
    return [str(path.relative_to(root)),url,'Wellcome Collection','missing',c['label'],'']
with ThreadPoolExecutor(max_workers=4) as pool, (root/f'{ms}-images.tsv').open('w',newline='') as f:
    writer=csv.writer(f,delimiter='\t',lineterminator='\n')
    writer.writerow(['path','url','institution','retrieved_UTC','version','sha256'])
    for row in pool.map(fetch,range(len(canvases))):
        writer.writerow(row)
        f.flush()

"""Preserve IIIF originals from Bayerische Staatsbibliothek Clm 14504."""
import json,sys,concurrent.futures,urllib.request
from pathlib import Path
src=Path('originals')
j=json.load(open(src/'clm.json'))['sequences'][0]['canvases']
def get(k):
    u=j[k-1]['images'][0]['resource']['@id']
    assert u==f'https://api.digitale-sammlungen.de/iiif/image/v2/bsb00046291_{k:05d}/full/full/0/default.jpg'
    fn=src/f'clm{k:04d}.jpg'
    if fn.exists():return
    try:
        data=urllib.request.urlopen(u,timeout=25).read()
        if data.startswith(b'\xff\xd8'):
            fn.write_bytes(data)
        else: print('not jpg',k)
    except OSError as e: print(k,e,flush=True)
with concurrent.futures.ThreadPoolExecutor(5) as pool:
    list(pool.map(get,range(int(sys.argv[1]),int(sys.argv[2])+1)))

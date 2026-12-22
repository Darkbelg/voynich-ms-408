"""Archive the JPEG sequence identified by the Pavia library's public IIIF manifest."""
from pathlib import Path
import json
from concurrent.futures import ThreadPoolExecutor
import time, urllib.request, io
from PIL import Image
root=Path(__file__).parent/'originals'
scans=json.loads((root/'pavia-manifest.json').read_text())['sequences'][0]['canvases']
dest=root/'pages'
dest.mkdir(exist_ok=True)
def getpage(i):
    c=scans[i-1]
    url=c['images'][0]['resource']['@id']
    assert url.startswith("https://www.bibliotecadigitale.unipv.eu/iiif-server/")
    path=dest/f'{i:04d}.jpg'
    if path.exists(): return
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url,timeout=40) as r:
                body=r.read()
            with Image.open(io.BytesIO(body)) as im:
                im.load()
                assert im.format=='JPEG' and im.width>700,(im.format,im.width)
            path.write_bytes(body)
            if i%50==0 or i in [68,69,70,350,351,352]: print(i,im.size,len(body),flush=True)
            return
        except Exception as e:
            if attempt==2: print('error',i,str(e),flush=True)
            time.sleep(2**attempt)
if __name__=='__main__':
    order=list(range(55,80))+list(range(345,365))+list(range(1,565))
    with ThreadPoolExecutor(max_workers=6) as pool:
        list(pool.map(getpage,dict.fromkeys(order)))

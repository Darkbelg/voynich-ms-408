"""Preserve original images of the Vatican Library's IIIF sequence in canvas order."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json,time,requests
from PIL import Image
from io import BytesIO

root = Path(__file__).parent / 'originals'
folder = root / 'vat4087'
folder.mkdir(exist_ok=True)
canvases = json.loads((root / 'vat4087.json').read_text())['sequences'][0]['canvases']
def url(c):
    base = c['images'][0]['resource']['service']['@id']
    prefix = 'https://digi.vatlib.it/iiifimage/MSS_Vat.lat.4087/'
    assert base.startswith(prefix)
    return base + '/full/full/0/default.jpg'
def file(i):
    return folder / f'{i:04d}.jpg'
def fetch(i):
    c = canvases[i-1]
    if file(i).is_file():
        return
    for attempt in range(4):
        try:
            r = requests.get(url(c),timeout=45)
            r.raise_for_status()
            pic = Image.open(BytesIO(r.content))
            pic.load()
            assert pic.format=='JPEG' and pic.size==(c['width'],c['height'])
            file(i).write_bytes(r.content)
            if i%20==0 or i in (84,152,153):
                print(i,c['label'],pic.size,flush=True)
            time.sleep(.25)
            return
        except Exception as e:
            print(i,attempt,str(e),flush=True)
            time.sleep(2**(attempt+1))
if __name__=='__main__':
    order=sorted(range(1,1+len(canvases)),key=lambda i:i not in [78,84,*range(150,157)])
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(fetch,order))
    print('Missing', [i for i in order if not file(i).exists()])

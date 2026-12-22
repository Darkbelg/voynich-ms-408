from pathlib import Path
import json,requests,time,sys
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
manifest=json.load(open('originals/vmanifest.json'))
assert len(manifest['items'])==224
session=requests.Session()
def fetch(n):
    obj=manifest["items"][n-1]["items"][0]["items"][0]["body"]
    url=obj['id']
    assert url.startswith("https://api.onb.ac.at/iiif/image/v3/10020524/") and url.endswith("/full/max/0/default.jpg")
    path=Path(f"originals/c{n:03}.jpg")
    for retry in range(3):
        try:
            if not path.exists():
                resp=session.get(url,timeout=18)
                resp.raise_for_status()
                from io import BytesIO
                im=Image.open(BytesIO(resp.content))
                im.load()
                assert im.size==(obj['width'],obj['height'])
                path.write_bytes(resp.content)
                time.sleep(1.25)
            else: im=Image.open(path)
            if n<=19:
                im.thumbnail((300,420)); im.save(f"derived/thumb{n}.jpg")
            return
        except Exception as e: print(e,flush=True);time.sleep(2.5)
if __name__=="__main__":
    with ThreadPoolExecutor(1) as pool:list(pool.map(fetch,range(int(sys.argv[1]),int(sys.argv[2])+1)))

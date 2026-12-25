"""Fetch the complete set of 192 ÖNB facsimiles identified by the archived manifest."""
import json, time, io, concurrent.futures, subprocess
from pathlib import Path
from PIL import Image

canvases = json.loads(Path("originals/manifest.json").read_text())["items"]
assert len(canvases)==192

def fetch(i):
    item=canvases[i-1]["items"][0]["items"][0]["body"]
    url=item["id"]
    assert url.startswith("https://api.onb.ac.at/iiif/image/v3/131D8789/") and url.endswith("/full/max/0/default.jpg")
    path=Path(f"originals/c{i:03}.jpg")
    if path.exists(): return
    for attempt in range(3):
        try:
            content=subprocess.check_output(["curl","-fsSL","--max-time","60",url])
            with Image.open(io.BytesIO(content)) as im:
                assert im.size==(item["width"],item["height"]) and im.format=="JPEG"
                im.verify()
            path.write_bytes(content)
            time.sleep(.45)
            return
        except Exception as exc:
            print(i,exc,flush=True)
            time.sleep(2**attempt)
    print("Unavailable",i,flush=True)

if __name__=="__main__":
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        list(pool.map(fetch,[*range(40,48),*range(6,40),*range(1,6),*range(48,193)]))

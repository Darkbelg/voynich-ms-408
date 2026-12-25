"""Retry missing facsimiles with persistent connections."""
import io, time, threading, requests, concurrent.futures
from fetch import canvases, Image, Path

local=threading.local()
def get(i):
    path=Path(f"originals/c{i:03}.jpg")
    if path.exists(): return
    if not hasattr(local, "http"): local.http=requests.Session()
    item=canvases[i-1]["items"][0]["items"][0]["body"]
    url=item["id"]
    assert url.startswith("https://api.onb.ac.at/iiif/image/v3/131D8789/") and url.endswith("/full/max/0/default.jpg")
    for attempt in range(5):
        try:
            r=local.http.get(url,timeout=18)
            r.raise_for_status()
            with Image.open(io.BytesIO(r.content)) as im:
                assert im.size==(item["width"],item["height"]) and im.format=="JPEG"
                im.verify()
            if not path.exists(): path.write_bytes(r.content)
            time.sleep(.8)
            return
        except Exception as exc:
            print(i,exc,flush=True)
            time.sleep(1.0)
    print("Unavailable",i,flush=True)

if __name__=="__main__":
    with concurrent.futures.ThreadPoolExecutor(2) as pool:
        list(pool.map(get,range(1,193)))

"""Verify only the active release's originals against Yale's local index."""
from catalogue import *
import sys

def verify(phase):
    scans,_=release(phase)
    matched=[]
    for row in table(ROOT/"index.csv"):
        n=int(row["order"])
        if n not in scans:continue
        s=scans[n]
        assert s["source"]==row["file"] and s["yale_id"]==row["image_id"]
        assert [int(row[k]) for k in ("width","height")]==frame(s)[2:]
        h=hashlib.sha256()
        with (ROOT/s["source"]).open("rb") as f:
            for part in iter(lambda:f.read(2**20),b""):h.update(part)
        assert h.hexdigest()==row["sha256"]
        matched.append(dict(**s,url=row["yale_original_url"],sha256=h.hexdigest()))
    assert len(matched)==len(scans)
    write(HERE/phase/"sources.jsonl",matched)
    print("Matched original paths, dimensions, IDs and SHA-256:",len(matched))

if __name__=="__main__":verify(sys.argv[1])

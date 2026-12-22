"""Rebuild source ledger from the Florence manifest, listing unsaved canvases too."""
from pathlib import Path
import csv
import datetime
import hashlib
import json

base = Path(__file__).parent
dates = {}
if (base / "sources.tsv").exists():
    with (base / "sources.tsv").open() as f:
        dates = {row["local_path"]:row["retrieved"] for row in csv.DictReader(f, delimiter="\t")}
records = []
missing = []
library = "Biblioteca Medicea Laurenziana, Florence"
sig = "IT:FI0100_Plutei_73.16"

def add(relpath, url, author, ref):
    data = (base / relpath).read_bytes()
    stamp = datetime.datetime.fromtimestamp((base / relpath).stat().st_mtime, datetime.timezone.utc)
    records.append([relpath, url, author, dates.get(relpath, stamp.date().isoformat()), ref, hashlib.sha256(data).hexdigest()])

add("originals/illustrations.pdf", "https://www.eb-j.org/pdfViewer/articles/ODc3",
    "Loren C. MacKinney, Wellcome Historical Medical Library, Wellcome Collection",
    "Medical Illustrations in Medieval Manuscripts (1965), hwgd824q, CC BY-NC")
manifest = "originals/florence.json"
add(manifest, "https://tecabml.contentdm.oclc.org/iiif/2/plutei:1227159/manifest.json",
    library, sig+" manifest")
canvases = json.loads((base / manifest).read_text())["sequences"][0]["canvases"]
for index, c in enumerate(canvases):
    url = c["images"][0]["resource"]["@id"]
    label = c["label"]
    path = f"originals/florence/{index:03d}.jpg"
    if (base / path).exists():
        assert (base / path).read_bytes().endswith(b"\xff\xd9")
        add(path, url, library, sig + " • " + label)
    else:
        status = "Volume transfer stopped after repeated timeouts"
        if index in [63,66,73,74,107,108,109,223,225,231,232]:
            status = "Timeout after 35 seconds"
        if index == 72:
            status = "HTTP 502"
        missing.append([index, label, url, status, path])
for fn, header, rows in [
    ("sources.tsv", ["local_path","original_url","institution_or_author","retrieved","version_or_id","sha256"], records),
    ("missing.tsv", ["index","label","url","reason","target"], missing),
]:
    with (base / fn).open("w") as out:
        w = csv.writer(out, delimiter="\t", lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)

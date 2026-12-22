"""Generate offline reader labels and verify the image and source registers."""
import csv
from hashlib import sha256
import json
from pathlib import Path
from PIL import Image

root = Path(__file__).resolve().parent

def check(name):
    with (root/name).open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    files = {}
    for row in rows:
        if row["missing_reason"]:
            continue
        path = root / row["local_path"]
        assert sha256(path.read_bytes()).hexdigest() == row["sha256"], path
        files[row["local_path"]] = row
    print(name, len(files), "verified,", len(rows)-len(files), "missing")
    return files

check("sources.tsv")
images = check("images.tsv")
manifest = json.loads((root / "originals/manifest.json").read_text())
assert len(images) == len(manifest["items"]) == 334
sequence = []
for number, page in enumerate(manifest["items"], 1):
    path = f"originals/h277/{number:03d}.jpg"
    record = images[path]
    url = page['items'][0]['items'][0]['body']['id']
    assert record["original_url"] == url
    with Image.open(root / path) as im:
        im.load()
        assert im.size == (int(record["width"]), int(record["height"]))
    sequence.append([page["label"], url])
assert len(set(row["sha256"] for row in images.values())) == 334
(root / "pages.js").write_text("// From originals/manifest.json via build.py\nconst pages = " + json.dumps(sequence, ensure_ascii=False).replace("], [", "],\n[") + ";\n")

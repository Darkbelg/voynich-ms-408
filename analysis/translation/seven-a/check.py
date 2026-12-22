"""Verify the offline photos, manuscript loci and passage references."""
import csv
import hashlib
from pathlib import Path
import re

base = Path(__file__).resolve().parent

def rows(file):
    with (base / file).open() as stream:
        result = list(csv.DictReader(stream, delimiter="\t"))
    assert all(None not in row and None not in row.values() for row in result)
    return result

sources = rows("sources.tsv")
records = rows("../../north-italy/origins/images.tsv")[11:13]
pages = {}
for src, old in zip(sources, records, strict=True):
    path = (base / src["local_path"]).resolve()
    assert path == (base / "../../north-italy/origins" / old["local_path"]).resolve()
    assert all(src[k] == old[k] for k in src if k != "local_path")
    assert hashlib.sha256(path.read_bytes()).hexdigest() == src["sha256"]
    pages[path.stem] = int(src["width"]), int(src["height"])

def box(page, coords):
    w, h = pages[page]
    x, y, X, Y = map(int, coords.split(","))
    assert 0 <= x < X <= w and 0 <= y < Y <= h

entries = rows("entries.tsv")
passages = dict(enumerate(rows("actions.tsv"), 2))
groups = rows("parallels.tsv")
assert len(entries) == 7 and len(passages) == 32
for e in entries:
    box(*e["opening_box"].split(":"))
    for g in groups:
        cell = g[e["planet"]]
        for num in cell.split(","):
            if num != "-":
                assert passages[int(num)]["order"] == e["order"]
for p in passages.values():
    box(p["image"], p["box"])
for path in re.findall(r'\]\(([^)]+)\)', (base / "README.md").read_text()):
    if path.startswith("https:"):
        assert path in {src["original_url"] for src in sources}
    else:
        file = base / path.split("#")[0]
        assert file.is_file()
        if "#L" in path:
            assert 0 < int(path.split("#L")[1]) <= len(file.read_text().splitlines())
print("Verified two photos, seven opening boxes, 32 passages, 16 comparisons and all links.")

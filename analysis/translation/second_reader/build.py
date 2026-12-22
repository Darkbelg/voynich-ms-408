"""Recheck the photographed passages and make a local index against the shared inventory."""
import csv
import hashlib
import json
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SCANS = [139, 142, 140, 180, 178, 36, 162]
VIEWS = [
    (139, "f77r", (630, 1170, 1390, 1440), 139023005, 139023021,
     "Two cups after the middle tall pair, then one after the next."),
    (142, "f78v", (1490, 575, 2250, 845), 142007015, 142007031,
     "The same contrast. The high right turn above the last pair is filled."),
    (140, "f77v", (948, 880, 1880, 1170), 140003008, 140003031,
     "Seven more positions fit before the same last six. Compare the narrow gap between 022 and 023."),
    (180, "f102r2", (5850, 2600, 6180, 2780), 180121001, 180121009,
     "Book proposal. I cannot verify the independent cup beside the second shaft, the following leg or the full loop."),
    (36, "f18v", (2260, 850, 2670, 1080), 36007020, 36007026,
     "Compared with my shorter opening on f102r2, the oval immediately before the final two lobes is absent."),
    (162, "f88v", (1180, 1060, 1652, 1240), 162005012, 162005019,
     "The last form has an upright loop with a diagonal tail. The preceding low enclosure may be open."),
    (180, "f102r2", (5100, 2200, 7980, 3420), 180121001, None,
     "Two pale runs by separate brown specimens and darker traces in the green cylinder."),
    (178, "f101r", (2920, 45, 7420, 2660), 178010001, None,
     "The upper drawings share the writing below. I cannot assign a run to any one of them.")
]
raw = subprocess.check_output(["node", "analysis/parallel/inventory.cjs", "--mode", "forms",
                               *map(str, SCANS)], cwd=ROOT, text=True)
marks = [json.loads(row) for row in raw.splitlines()]
by_id = {m["id"]: m for m in marks}
sources = {}
with (ROOT / "analysis/dictionary/10-review/corpus/sources.csv").open() as stream:
    for source in csv.DictReader(stream):
        scan = int(source["order"])
        if scan not in SCANS:
            continue
        assert hashlib.sha256((ROOT / source["file"]).read_bytes()).hexdigest() == source["sha256"]
        source["file"] = "../../../" + source["file"]
        sources[scan] = source
with (HERE / "sources.tsv").open("w") as stream:
    writer = csv.DictWriter(stream, fieldnames=sources[139], delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(sources.values())

html = ['''<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Seven colour photographs from MS 408</title>
<link rel="stylesheet" href="../../font/forms.css">
<style>
body{max-width:950px;margin:auto;padding:1rem;font:17px/1.5 system-ui;color:#29241c;background:#faf9f4}
a{color:#145c63} h1,h2{font-family:Georgia,serif;line-height:1.15}
section{margin:2rem 0;border-top:1px solid #c8c3b9} .plate{position:relative;overflow:hidden}
img{position:absolute;height:auto} .sign{font:400 2.8rem/1.6 "MS 408 Forms";text-decoration:none;color:#28221c;text-rendering:geometricPrecision}
.insert{background:#ffdfab} .sign:hover,.sign:focus{background:#a7e6df}
small{display:block;color:#544c41} p{max-width:75ch}
</style><main><h1>Three lines and a possible plant label</h1>
<p>Choose a sign to check its position in the visual book. The drawings below each photograph follow the book. Small spaces separate indexed runs. The seven intervening positions on f77v are shaded.</p>''']
sequences = []
keep = set()
for scan, folio, (x, y, right, bottom), first, last, note in VIEWS:
    src = sources[scan]
    w, h = right - x, bottom - y
    img = f"../../parallel/plates/{scan:03d}.jpg"
    assert (HERE / img).is_file()
    panel = by_id[first]["panels"][0]
    html.append(f'''<section id="i{first}-{last or "context"}"><h2>{folio} · Scan {scan}</h2>
<p>{note}</p><div class="plate" style="aspect-ratio:{w}/{h};max-width:{w * 2}px">
<img src="{img}" alt="{folio} x{x}–{right} y{y}–{bottom}" style="width:{int(src['width'])*100/w:.6f}%;left:{-100*x/w:.6f}%;top:{-100*y/h:.6f}%"></div>''')
    if last:
        group = [by_id[i] for i in range(first, last + 1)]
        assert group == [m for m in marks if first <= m["id"] <= last]
        sequences.append([m["variant"] or m["code"] for m in group])
        word = None
        for m in group:
            number = m["id"]
            keep.add(number)
            if word and m["word"] != word:
                html.append(" &nbsp; ")
            word = m["word"]
            token = m.get("formToken") or m["token"]
            color = " insert" if 140003019 <= number <= 140003025 else ""
            label = f"{number} · {m['variant'] or m['code']} · {m['box']}"
            html.append(f'<a class="sign{color}" title="{label}" href="../../parallel/index.html#{scan}/{panel}/{number}">{token}</a>')
        html.append(f"<small>Ink {first}–{last}</small>")
    html.append(f'''<small>x{x}–{right} y{y}–{bottom} · <a href="{src['file']}">Local TIFF</a> ·
<a href="{src['yale_original_url']}">Yale</a> · <a href="../../reading-book/index.html#{scan}/{first}/0">Reading book</a></small></section>''')
a, b, c, label, herb, other = sequences
assert a == b == c[:11] + c[18:]
assert c[11:18] == ["G1", "G87", "G64", "G75", "G3", "G296", "G75"]
assert label[-5:] == ["G64", "G57", "G63", "G87", "G64"]
assert herb == other[:6] + ["G64"]
assert other[-2:] == ["G87", "G54"]
html.append("</main></html>")
(HERE / "index.html").write_text("".join(html))
with (HERE / "ink.tsv").open("w") as out:
    table = csv.writer(out, delimiter="\t", lineterminator="\n")
    fields = "scan word id aliases part code variant slants tentative box panels status".split()
    table.writerow(fields)
    for m in marks:
        if m["id"] in keep or m["word"] in [17801001,17801201,17801601,17801608,18096201,18012201]:
            table.writerow([m.get(k) for k in fields])
for name in ["index.html", "README.md", "comparison-first.md", "first-pass.md"]:
    for link in re.findall(r'(?:href="|src="|\]\()([^"\)\n#]+)', (HERE / name).read_text()):
        if not link.startswith("https://"):
            assert (HERE / link).exists(), link
print("Verified seven scans, repeated positions, seven-position interval and local links.")

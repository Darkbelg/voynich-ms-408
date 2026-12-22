"""Export the independent historical comparison from the manual readings."""
from pathlib import Path
import argparse
import csv
import hashlib
import io
import json
import re

HERE = Path(__file__).resolve().parent
LEAD = "../../bouchard-overlap/originals/research/2026-11-17-f69v-mansions/agrippa_sources.json"
REV = "816e49d80f5451d258511b551060feb070ea9d41"
AUTHOR = "Heinrich Cornelius Agrippa von Nettesheim, Stiftung der Werke von C.G.Jung, Zürich / e-rara"
VERSION = "De occulta philosophia libri tres, [Köln] [Soter] [1533], VD16 ZV 269, doi:10.3931/e-rara-4309"
BASE = "https://www.e-rara.ch"
PAGES = {175:"CLXXV", 176:"CLXXVI", 177:"CLXXVII", 178:"CLXXVIII"}
FIRST = ["healing","health","healer_work","purging","drinking_medicine","sea","land","journey","divorce","captives_out"]
HASHES = {
    LEAD: "65b49347bfc7ae999993bf5b8b100de8f920cb09d0ea0ff6bd19df4a8330fe68",
    "originals/manifest.json": "202bee9e1980509bc0d3ac89525c3ab79516af2eac6a7a4e91d89e35d490989e",
    "originals/agrippa.pdf": "6437573e05ed7ab638911757edd60bfd71dfdc720dbb376451ca8c83aaa692c4",
    "originals/1343389.jpg": "4c9e43fd2fc093e91d52aeb4d509fe2a52b7345ff96329508250a8185c039e77",
    "originals/1343390.jpg": "0edee599a24f482e9c7aa65da92b5258d2d5c840f242083a197e1ea477ffa21a",
    "originals/1343391.jpg": "8da7ca0316aa03f8e58d06802d2848dbb0d4fcc01a44ce6c5db580ed82becbd8",
    "originals/1343392.jpg": "0e0bc2f1930d0903075ca40ee019eacddff1802c8ec3a824afb79921832ea990",
}

def register():
    lead = json.loads((HERE / LEAD).read_text())
    manifest = json.loads((HERE / "originals/manifest.json").read_text())
    canvases = manifest["sequences"][0]["canvases"]
    assert lead["manifest"] == manifest["@id"] and len(canvases) == 393
    urls = {
        LEAD: f"https://github.com/alxbouchard/voynich-research/blob/{REV}/research/2026-11-17-f69v-mansions/agrippa_sources.json",
        "originals/manifest.json": manifest["@id"],
        "originals/agrippa.pdf": BASE + "/download/pdf/1343192.pdf",
    }
    by_page = {}
    for page, numeral in PAGES.items():
        canvas = canvases[page + 19]
        assert canvas["label"] == numeral
        url = canvas["images"][0]["resource"]["service"]["@id"] + "/full/1400,/0/default.jpg"
        path = "originals/" + canvas["@id"].split("/")[-1] + ".jpg"
        by_page[page] = path, url
        urls[path] = url
        if str(page) in lead["pages"]:
            src = lead["pages"][str(page)]
            assert src["image"] == url and src["sha256_derivative"] == HASHES[path]
    assert urls.keys() == HASHES.keys()
    rows = []
    for path, url in urls.items():
        h = hashlib.sha256()
        with (HERE / path).open("rb") as f:
            for chunk in iter(lambda: f.read(1024 * 1024), b""):
                h.update(chunk)
        assert h.hexdigest() == HASHES[path], path
        metadata = ("alxbouchard (GitHub)", "2026-12-17", REV) if path == LEAD else (AUTHOR, "2026-12-22", VERSION)
        rows.append([path, url, *metadata, HASHES[path]])
    return by_page, [["local", "url", "author_institution", "retrieved_utc", "edition_or_commit", "sha256"], *rows]

def features(by_page):
    with (HERE / "readings.tsv").open(encoding="utf-8", newline="") as f:
        readings = list(csv.DictReader(f, delimiter="\t"))
    assert [int(r["slot"]) for r in readings] == list(range(1,29))
    all_keys = {x for r in readings for key in ("plus","minus") for x in r[key].split()} - {"."}
    keys = FIRST + sorted(all_keys - set(FIRST))
    header = ["slot","quarter","position","chapter","page","pdf_page","local","online","xyxy","good_day",*keys]
    result = [header]
    for slot, r in enumerate(readings, 1):
        assert None not in r and all(r.values())
        locations = []
        for band in r["page_bands"].split("|"):
            page, top, bottom = map(int, re.fullmatch(r"(\d+):(\d+)-(\d+)", band).groups())
            x0,x1 = (125,1055) if page%2 else (300,1250)
            assert 0 < top < bottom < 1900
            locations.append([str(page),str(page+21),*by_page[page],f"{x0},{top},{x1},{bottom}"])
        cols = ["|".join(s) for s in zip(*locations)]
        signs = {}
        for field, value in (("plus","+"),("minus","-")):
            if r[field] != ".":
                for k in r[field].split():
                    assert k not in signs and k in keys
                    signs[k] = value
        quarter, position = divmod(slot-1,7)
        result.append([slot,quarter+1,position+1,"II.33",*cols,"?",*(signs.get(k,".") for k in keys)])
    checks = {
        "healing": ([14,22,23,27], []), "health": ([5],[]), "healer_work": ([],[6]),
        "sea": ([3,14,17],[12,19,27]), "land": ([],[14]), "divorce": ([15,21,23,25],[]),
        "captives_out": ([11,13,16,18,22,23], []), "purging": ([],[]), "drinking_medicine": ([],[]),
    }
    for k, expected in checks.items():
        for sign, ids in zip("+-",expected):
            assert [r[0] for r in result[1:] if r[header.index(k)] == sign] == ids, k
    for pattern, expected in ((r"\bsan\w+", [5,14,22,23,27]), (r"\bdiuorti\w*", [15,21,23,25]),
                              (r"\bnauigant\w*", [3,12,14,17,19,27])):
        assert [int(r["slot"]) for r in readings if re.search(pattern,r["action_latin"])] == expected
    return result

def publish(file, rows, check):
    buff = io.StringIO()
    csv.writer(buff, delimiter="\t", lineterminator="\n").writerows(rows)
    data = buff.getvalue().encode()
    if check:
        assert (HERE / file).read_bytes() == data, file
    else:
        (HERE / file).write_bytes(data)
    print(file, len(rows)-1, "rows,", len(rows[0]), "columns")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    pages, sources = register()
    matrix = features(pages)
    publish("sources.tsv", sources, args.check)
    publish("matrix.tsv", matrix, args.check)

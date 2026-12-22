"""Reproduce the offline source register and the complete literal search in Choulant."""
import argparse
import csv
import hashlib
import io
import os
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
REGISTERS = (
    ("claim-review/sources/SOURCES-commonness-a-02.tsv", {2: "Choulant"}),
    ("claim-review/sources/SOURCES-a-02.tsv", {5: "Alphita", 6: "Alphita-OCR"}),
    ("claim-review/sources/SOURCES-a-09.tsv", {15: "Fischer", 16: "Fischer-text"}),
    ("reproductive-tests/01-plants/sources.csv", {240: "Auslasser-130r", 244: "Auslasser-136r"}),
    ("north-italy/us/sources.tsv", {287: "Morgan-19r", 301: "Morgan-25v", 395: "Morgan-64v", 398: "Morgan-65v"}),
    ("north-italy/herbals/sources.tsv", {1410: "Marciana-352r", 1411: "Marciana-352v"}),
)
MATERIAL = {
    3806: "effect", 4195: "effect", 7176: "effect", 7232: "effect", 7836: "plant name in verse",
    7892: "editor's note on the same name", 8178: "effect", 10577: "effect", 13260: "index to same name",
}

def table(rows):
    out = io.StringIO()
    csv.writer(out, delimiter="\t", lineterminator="\n").writerows(rows)
    return out.getvalue()

def metadata():
    sources = [["key", "relative_path", "url_or_derivation", "author_institution", "retrieved", "edition_or_locator", "sha256", "register"]]
    paths = {}
    for register, ids in REGISTERS:
        file = ROOT / "analysis" / register
        with file.open(encoding="utf-8-sig", newline="") as stream:
            for n, row in enumerate(csv.DictReader(stream, delimiter="," if file.suffix == ".csv" else "\t"), 2):
                if n not in ids:
                    continue
                loc = ROOT / row["local_path"] if "local_path" in row else file.parent / row["path"]
                digest = hashlib.sha256(loc.read_bytes()).hexdigest()
                assert digest == row["sha256"], loc
                paths[ids[n]] = loc
                author = row.get("author_or_institution") or row.get("creator") or row.get("institution") or row["author_institution"]
                date = row.get("retrieved") or row.get("date_retrieved") or row.get("retrieved_UTC") or row["retrieved_utc"]
                version = row.get("version") or row.get("locator") or row.get("version_or_scope") or ids[n]
                sources.append([ids[n], os.path.relpath(loc, HERE), row["url"], author, date, version, digest, f"{os.path.relpath(file, HERE)}#L{n}"])
    assert len(paths) == sum(len(ids) for _, ids in REGISTERS)
    return table(sources), paths

def choulant(file):
    rows = [["line", "classification", "OCR_line_without_outer_whitespace"]]
    for n, text in enumerate(file.read_text().split("\n"), 1):
        if re.search(r"\b[uv]eneris\b", text, re.I):
            rows.append([n, MATERIAL[n], text.strip()])
    assert [r[0] for r in rows[1:]] == sorted(MATERIAL)
    return table(rows)

def check_links():
    prose = (HERE / "README.md").read_text()
    urls = []
    for path in re.findall(r'\]\(([^)]+)\)', prose):
        if path.startswith("https://"):
            urls.append(path.split("#")[0])
            continue
        offline, _, fragment = path.partition("#")
        file = HERE / offline
        assert file.is_file(), file
        if fragment.startswith("L"):
            assert 0 < int(fragment[1:]) <= len(file.read_text().split("\n")), path
    register = (HERE / "sources.tsv").read_text()
    for url in urls:
        assert url in register, url

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true", help="create or refresh both tables")
    args = parser.parse_args()
    sources, paths = metadata()
    for name, result in (("sources.tsv", sources), ("choulant.tsv", choulant(paths["Choulant"]))):
        if args.write:
            (HERE / name).write_text(result)
        assert (HERE / name).read_text() == result, name
    check_links()
    print(f"Verified {len(paths)} sources, {len(MATERIAL)} literal matches, local links and registered URLs.")

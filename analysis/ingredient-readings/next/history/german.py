"""Reproduce the F120 section screen from the archived text and prior line register."""
from collections import Counter
from pathlib import Path
import csv
import hashlib
import tarfile
from xml.etree import ElementTree

HERE = Path(__file__).resolve().parent
REF = HERE.parents[2] / "germanic/ref"


def expand(ranges):
    rows = set()
    for spec in ranges.split(","):
        bounds = spec.split("-")
        rows.update(range(int(bounds[0]), int(bounds[-1]) + 1))
    return rows


def main():
    with (HERE / "german-prior.tsv").open() as f:
        prior = {r[0]: expand(r[1]) for r in list(csv.reader(f, delimiter="\t"))[1:]}
    archive = REF / "originals/ReF-v1.0.2.tar.gz"
    assert hashlib.sha256(archive.read_bytes()).hexdigest() == (
        "288a478d02de5796d14faa0b669879dc6bf67c47e2d7ee261815e15120b99f0e")
    with tarfile.open(archive, "r|gz") as tar:
        member = next(m for m in tar if m.name == "./ReF-v1.0.2/ref-mlu/F120.xml")
        raw = tar.extractfile(member).read()
    assert hashlib.sha256(raw).hexdigest() == (
        "3eb0482fe320e8d6649c12ad6454cf6b0bde27010918d1c020fa55e0965a7c91")
    root = ElementTree.fromstring(raw)
    text = (REF / "data/ref_F120_diplomatic.txt").read_bytes()
    assert hashlib.sha256(text).hexdigest() == (
        "0dd8c47b591e22940880e9c557846eeed3d6aef3d7c1aeaca1e3333271c0d046")
    rows = text.decode().splitlines()
    print("Lines, nonempty lines, words", len(rows), sum(map(bool, rows)), len(text.split()))
    print("Line ranges in the register count once", len(set.union(*prior.values())))
    print("Distinct line numbers in earlier outputs", len(prior["display"]))
    pages, starts, where = [], {}, {}
    for node in root.find("layoutinfo"):
        if node.tag == "page":
            page = int(node.get("no")) * 2 + (node.get("side") == "v")
            pages.append(page)
        if node.tag == "line":
            line = int(node.get("id")[1:])
            where[line] = f"{page // 2}{'rv'[page % 2]}.{node.get('name')}"
            bounds = node.get("range").split("..")
            a, b = [int(x[1:].split("_")[0]) for x in (bounds[0], bounds[-1])]
            for n in range(a, b + 1):
                starts.setdefault(f"t{n}", line)
    print("Page sides", len(pages), "gaps before",
          [f"{b // 2}{'rv'[b % 2]}" for a, b in zip(pages, pages[1:]) if b != a + 1])
    headings = [starts[t.get("range").split("..")[0]]
                for t in root.findall("shifttags/title")]
    assert headings == sorted(set(headings))
    assert len(rows) == len(where) and max(set.union(*prior.values())) <= len(rows)
    print("Title starts", len(headings), "first", headings[0])
    counts = Counter()
    print("from\tto\tfolio.line\tprior overlap")
    for first, following in zip(headings, headings[1:] + [len(rows) + 1]):
        tags = [label for label, numbers in prior.items()
                if numbers.intersection(range(first, following))]
        counts[bool(tags), first >= 2597] += 1
        print(first, following - 1, where[first], ",".join(tags) or "-", sep="\t")
    for late in [False, True]:
        print("From 2597" if late else "Before 2597", "overlap", counts[True, late],
              "no recorded overlap", counts[False, late])


if __name__ == "__main__":
    main()

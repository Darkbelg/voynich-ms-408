"""Find photographs to check, using the parallel book as a location index.

Use reviewed groups and local subdivisions, retaining order and boundaries.
No sound or word values. Do not edit the index. Python 3, standard library.
"""
import csv
import json
from collections import Counter
from itertools import groupby, product
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAR = HERE.parent / "parallel"


def locations(page):
    scan = page["scan"]
    text = (PAR / "data" / f"{scan:03}.js").read_text().strip()
    rows = json.loads(text.removeprefix(f"receive({scan},").removesuffix(");"))
    assert len(rows) == page["size"]
    aliases = {b for field in ("joined", "shared") for a, b in page.get(field, [])}
    for ink, run, label, symbol, angle, x, y, u, v, feature in rows:
        if ink in aliases:
            continue
        key = str(ink)
        if key in page.get("details", {}):
            bits = [(g, t) for g, t, *_ in page["details"][key]]
        elif key in page.get("separate", {}) or ink in page.get("folio", {}).get("ids", []):
            bits = [("barrier", False)]
        elif key in page.get("local13", {}) or key in page.get("raisedReturn", {}):
            bits = [("other", False)]
        else:
            bits = [(page.get("localGroups", {}).get(key, label), ink in page.get("tentative", []))]
        for g, tentative in bits:
            code = {"Group 296": "c", "Group 63": "h"}.get(g, ".")
            if g == "Held aside" or tentative:
                code = "?"
            yield run, ink, code, (x, y, u, v)


def main():
    pages = json.loads((PAR / "book.js").read_text().partition("=")[2].strip().rstrip(";"))["pages"]
    results = []
    counts = Counter()
    total = 0
    for page in pages:
        # Use the run prefix only as an index block. Never join separate
        # blocks, guess where a circular label resumes or skip an unknown.
        for block, seq in groupby(locations(page), key=lambda r: r[0] // 100):
            seq = list(seq)
            total += 1
            text = "".join(r[2] for r in seq)
            for a, b in product((1, 2, 3), repeat=2):
                pat = "c" * a + "h" + "c" * b + "h"
                for start in range(len(text) - len(pat) + 1):
                    word = text[start:start + len(pat)]
                    if word == pat:
                        status = "exact"
                    elif word.count("?") == 1 and "." not in word and all(
                            x in ("?", y) for x, y in zip(word, pat)):
                        status = "one open"
                    else:
                        continue
                    found = seq[start:start + len(pat)]
                    runs = list(dict.fromkeys(r[0] for r in found))
                    gap = "within" if len(runs) == 1 else "across"
                    whole = (start == 0 or seq[start-1][0] != runs[0]) and (
                        start+len(pat) == len(seq) or seq[start+len(pat)][0] != runs[-1])
                    xs, ys, us, vs = zip(*(r[3] for r in found))
                    counts[a, b, status, gap] += 1
                    results.append([page["scan"], page["label"], block, a, b, status,
                                    word, gap, int(whole), " ".join(map(str, runs)),
                                    " ".join(str(r[1]) for r in found),
                                    min(xs), min(ys), max(us), max(vs)])
    with (HERE / "locations.tsv").open("w") as f:
        out = csv.writer(f, delimiter="\t", lineterminator="\n")
        out.writerow("scan label block cups1 cups2 status shapes boundary full_runs runs ink x y x2 y2".split())
        out.writerows(results)
    print(len(pages), "scan records,", total, "blocks")
    for k, v in sorted(counts.items()):
        print(*k, v)


if __name__ == "__main__":
    main()

"""Recheck the f115r line 9 lacuna when the offline run list changes."""
import csv
from collections import Counter
from pathlib import Path
import re

WORDS = Path(__file__).resolve().parents[2] / "dictionary/10-review/visual/symbols/words.tsv"


def expand(match):
    """Expand only G13. Its first and last guides enclose the short slants."""
    return "✦" + "▼" * (len(match[1]) - 2) + "▷"


def check(path=WORDS):
    counts = Counter()
    scans = set()
    hits = []
    with path.open() as f:
        for i, row in enumerate(csv.DictReader(f, delimiter="\t"), 2):
            scans.add(row["scan"])
            counts[row["status"]] += 1
            if row["word"] == "20300901":
                continue
            sequence = re.sub(r"\[◢(\.{2,})\]", expand, row["symbols"])
            # Allow any extent of lost material. Retain the recorded run boundaries.
            if re.fullmatch("★.*●★✦▼▼▷", sequence):
                kind = "matching ends"
            elif re.fullmatch(r"★.●★✦▼*▷", sequence):
                kind = "different slant count"
            elif sequence == "?◆●★✦▼▼▷":
                kind = "unresolved initial"
            else:
                continue
            hits.append((kind, i, row["word"], row["folio"], row["symbols"], row["status"]))
    print(sum(counts.values()), "runs on", len(scans), "scans", dict(counts))
    print(sum(h[0] == "matching ends" for h in hits), "other runs with both ends")
    for hit in hits:
        print(*hit, sep="\t")
    return hits


if __name__ == "__main__":
    check()

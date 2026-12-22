"""Reproduce the external context forecast on development data only."""
import csv
from collections import Counter, defaultdict
from pathlib import Path

with (Path(__file__).resolve().parents[1] / "data/development.tsv").open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f, delimiter="\t"))
labels = "■△"
targets = {"◇▲" + x + "◆●★✚": x for x in labels}
short = {k[1:]: v for k, v in targets.items()}


def adjacent(i, step):
    j = i + step
    if 0 <= j < len(rows) and all(rows[i][k] == rows[j][k] for k in ("scan", "segment")):
        return rows[j]["text"]
    return ""


def cue(text, step):
    if text in targets:
        return "-"
    for mark in text[::step]:
        if mark in labels:
            return mark
        if mark == "?":
            break
    return "-"


def predict(text):
    return "■" if cue(text, 1) == "■" else "△"


sample = [(i, targets[r["text"]]) for i, r in enumerate(rows) if r["text"] in targets]
for step in (-1, 1):
    print("Side", step, Counter((x, cue(adjacent(i, step), step)) for i, x in sample))
print("Previous ends ★✚", Counter(x for i, x in sample if adjacent(i, -1) not in targets
                               and adjacent(i, -1).endswith("★✚")))
print("Following prefix", Counter((x, adjacent(i, 1).startswith(("▲■", "◇▲■")))
                                 for i, x in sample if cue(adjacent(i, 1), 1) == "■"))
for k in ("initial", "before", "after"):
    print(k, Counter((x, rows[i][k]) for i, x in sample))
print("Before clear by prediction", Counter((rows[i]["before"] == "clear", x, predict(adjacent(i, 1)))
                                            for i, x in sample))
groups = defaultdict(list)
for i, x in sample:
    row = rows[i]
    p = predict(adjacent(i, 1))
    groups[row["scan"], row["before"]].append((x, p, row["word"]))
for group, runs in groups.items():
    if len({x for x, _, _ in runs}) == 2:
        print(group, runs)
print("Shorter comparators, masking both families as neighbours",
      Counter((short[r["text"]], cue(adjacent(i, 1), 1) if adjacent(i, 1) not in short else "-")
              for i, r in enumerate(rows) if r["text"] in short))

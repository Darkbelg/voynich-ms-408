"""Run python3 score.py to check known one- and two-site forecasts against triples."""
import csv
import math
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean


def read(name):
    with (Path(__file__).resolve().parents[1] / name).open() as f:
        yield from csv.DictReader(f, delimiter="\t")


def trial(triples, reverse, close):
    far, end, ink = ("right", "left", "first") if reverse else ("left", "right", "last")
    pool = [t for t in triples if not close or (int(t["dl"]) < 15 and int(t["dr"]) < 15)]
    labels = sorted({t[end] for t in pool})
    for middle, right in [("G296", "G75"), ("G87", "G54")]:
        cue, target = (right, "G2") if reverse else ("G2", right)
        eligible = [t for t in pool if t["middle"] == middle]
        pair = f"{cue} {middle}"
        for b in sorted({t["band"] for t in eligible}):
            train = [t for t in eligible if t["band"] not in ("0", b)]
            cases = [t for t in eligible if t["band"] == b and t[far] == cue]
            one = Counter(t[end] for t in train)
            two = Counter(t[end] for t in train if t[far] == cue)
            n, m = sum(one.values()), sum(two.values())
            # Rank integer numerators so that floating point cannot settle a tie.
            d = n + len(labels)
            a = {k: one[k] + 1 for k in labels}
            z = {k: d * two[k] + 4 * a[k] for k in labels}
            e = d * (m + 4)
            old, new = max(labels, key=a.get), max(labels, key=z.get)
            if b == "0":
                print("close" if close else "all", pair, "reserve", old, "->", new,
                      target, f"{a[target]/d:.5f} -> {z[target]/e:.5f}",
                      "observed", sum(t[end] == target for t in cases), "/", len(cases))
            for t in cases:
                y = t[end]
                key = (reverse, close, t["scan"], t["ink"], t[ink])
                fields = (y, n, old, round(a[old]/d, 7), round(math.log2(a[y]/d), 8),
                          m, new, round(z[new]/e, 7), round(math.log2(z[y]/e), 8))
                yield key, (reverse, close, pair, "reserve" if b == "0" else "development"), fields


def main():
    triples = list(read("triples.tsv"))
    predictions, groups = {}, defaultdict(list)
    for rev in (0, 1):
        for close in (0, 1):
            for key, group, fields in trial(triples, rev, close):
                assert key not in predictions, key
                predictions[key] = fields
                groups[group].append(fields)
    count = len(predictions)
    for r in read("predictions.tsv"):
        if r["answer"] == "?":
            continue
        key = (int(r["rev"]), int(r["close"]), r["scan"], r["last"], r["ink"])
        got = (r["answer"], int(r["n1"]), r["guess1"], float(r["p1"]), float(r["log1"]),
               int(r["n2"]), r["guess2"], float(r["p2"]), float(r["log2"]))
        expected = predictions.pop(key)
        assert got == expected, (key, got, expected)
    assert not predictions, list(predictions)[:3]
    for r in read("scores.tsv"):
        if (r["base"], r["more"]) != ("1", "2"):
            continue
        group = (int(r["rev"]), int(r["close"]), r["context"], r["set"])
        cases = groups.pop(group)
        delta = [v[8] - v[4] for v in cases]
        stats = dict(n=len(cases), old=sum(v[2] == v[0] for v in cases),
                     new=sum(v[6] == v[0] for v in cases), changed=sum(v[2] != v[6] for v in cases),
                     bits=mean(delta), wins=sum(x > 0 for x in delta), loss=sum(x < 0 for x in delta))
        for name, value in stats.items():
            assert float(r[name]) == value, (group, name, r[name], value)
    assert not groups, groups.keys()
    print("Verified", count, "known one- and two-site prediction rows and their summaries.")


if __name__ == "__main__":
    main()

"""Compare the two independent visual surveys, without transcribed spacing."""
import csv
from itertools import groupby
from pathlib import Path
from statistics import median

HERE = Path(__file__).parent


def read(name):
    with (HERE / name).open() as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    for row in rows:
        row["point"] = int(row["head_x"]), int(row["head_y"])
        left = row.get("left_px", row.get("left_low_px"))
        right = row.get("right_px", row.get("right_low_px"))
        row["gaps"] = (int(left), int(right)) if left.isdigit() and right.isdigit() else None
    return rows


def summary(label, rows):
    gaps = [r["gaps"] for r in rows if r["gaps"]]
    result = [label, len(rows), len(gaps), median(l for l, r in gaps), median(r for l, r in gaps)]
    for threshold in (5, 10, 15):
        result.extend((sum(r-l >= threshold for l, r in gaps), sum(l-r >= threshold for l, r in gaps)))
    result.extend((sum(l <= 5 and r >= 15 for l, r in gaps), sum(r <= 5 and l >= 15 for l, r in gaps)))
    return result


def same_location(a, b):
    return (a["scan"] == b["scan"] and a["row"] == b["row"] and
            max(abs(u-v) for u, v in zip(a["point"], b["point"])) <= 8)


def compare():
    readers = [read(f"reader-{name}.tsv") for name in "ab"]
    primary = [[r for r in rows if r["status"] in ("clear", "likely")] for rows in readers]
    pairs = [(a, b) for a in primary[0] for b in primary[1] if same_location(a, b)]
    assert all(len({r[i]["point"] for r in pairs}) == len(pairs) for i in [0,1])
    assert all(bool(a["gaps"]) == bool(b["gaps"]) for a,b in pairs)
    with (HERE / "matched.csv").open("w") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["scan","row","x_a","y_a","x_b","y_b","right_minus_left_a","right_minus_left_b"])
        for a,b in pairs:
            out.writerow([a["scan"],a["row"],*a["point"],*b["point"],
                          *(r["gaps"][1]-r["gaps"][0] if r["gaps"] else "edge" for r in (a,b))])
    with (HERE / "counts.csv").open("w") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["selection","locations","flanked","median_left","median_right","right_5","left_5",
                      "right_10","left_10","right_15","left_15","right_strict","left_strict"])
        for i,name in enumerate("AB"):
            out.writerow(summary(name+" clear", [r for r in readers[i] if r["status"] == "clear"]))
            out.writerow(summary(name+" primary", primary[i]))
            out.writerow(summary(name+" all", readers[i]))
            common = [p[i] for p in pairs]
            out.writerow(summary(name+" common", common))
            first = [r for key, group in groupby(common, key=lambda x: (x["scan"],x["row"]))
                     for r in sorted(group, key=lambda x: x["point"])[:3]]
            out.writerow(summary(name+" first three per row", first))
            for scan in ("069","139","193"):
                out.writerow(summary(name+" common "+scan, [r for r in common if r["scan"] == scan]))
        rings = read("rings.tsv")
        out.writerow(summary("Single rings", [r for r in rings if r["status"] == "clear"]))


if __name__ == "__main__":
    compare()

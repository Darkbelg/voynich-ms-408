"""From analysis/reading-book run python3 -m evidence.link20.independent.check.

A unit is a site, retaining multiple codes inside a single site.
Both neighbours must be known, including for the pair controls.
"""
from collections import defaultdict
from .. import base

END = {"G296": "G75", "G87": "G54"}


def sample():
    by_middle = {key: defaultdict(list) for key in END}
    for row, sites, codes in base.segments(base.edition()):
        for i in range(1, len(codes)-1):
            first, mid, last = codes[i-1:i+2]
            if mid not in END or first in ("?", "!") or last in ("?", "!"):
                continue
            a, b, c = sites[i-1:i+2]
            by_middle[mid][row.s].append((first == "G2", last == END[mid],
                                          base.gap(a, b), base.gap(b, c)))
    return by_middle


def results(scans, limit):
    total = defaultdict(float)
    for data in scans:
        left = [x for l, r, x, y in data if l]
        right = [y for l, r, x, y in data if r]
        hits = [(x, y) for l, r, x, y in data if l and r]
        lc = sum(x < limit for x in left)
        rc = sum(y < limit for y in right)
        total["n"] += len(data)
        total["hits"] += len(hits)
        total["expected"] += len(left)*len(right)/len(data)
        total["close"] += sum(x < limit and y < limit for x, y in hits)
        total["exp_close"] += lc*rc/len(data)
        if hits:
            total["conditional"] += len(hits)*lc*rc/(len(left)*len(right))
    return total


def controls(scans, limit=15):
    """Report side-specific coverage and both-side matched coverage separately."""
    total = defaultdict(float)
    for data in scans:
        hits = [(x, y) for l, r, x, y in data if l and r]
        if not hits:
            continue
        left = [x for l, r, x, y in data if l and not r]
        right = [y for l, r, x, y in data if r and not l]
        total["hit_scans"] += 1
        for side, other, i in [("L", left, 0), ("R", right, 1)]:
            if other:
                total[side+"scans"] += 1
                total[side+"cover"] += len(hits)
                total[side+"obs"] += sum(z[i] < limit for z in hits)
                total[side+"exp"] += len(hits)*sum(g < limit for g in other)/len(other)
                total[side+"pairs"] += len(other)
                total[side+"narrow"] += sum(g < limit for g in other)
        if left and right:
            total["both_scans"] += 1
            total["cover"] += len(hits)
            total["obs"] += sum(x < limit and y < limit for x, y in hits)
            lp = sum(x < limit for x in left)/len(left)
            rp = sum(y < limit for y in right)/len(right)
            total["exp"] += len(hits)*lp*rp
            for i, side, p in [(0, "L", lp), (1, "R", rp)]:
                total[side+"joint_obs"] += sum(z[i] < limit for z in hits)
                total[side+"joint_exp"] += len(hits)*p
    return total


if __name__ == "__main__":
    for middle, mapping in sample().items():
        for label, wanted in [("all", None), ("reserve", True), ("development", False)]:
            scans = [rows for scan, rows in mapping.items()
                     if wanted is None or (base.panel(scan) == 0) == wanted]
            print(middle, label)
            for tag, values in [(t, results(scans, t)) for t in (10, 15, 20)] + [
                    ("controls", controls(scans))]:
                print(tag, " ".join(f"{k}={v:.8g}" for k, v in values.items()))

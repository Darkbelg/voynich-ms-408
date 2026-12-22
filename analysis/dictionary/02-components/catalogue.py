"""Offline working files for stage 02. Run with python3 -B catalogue.py --help."""
import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from PIL import Image

from measure import CELL, FIELDS, diagnose, grid, inside, original

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
ORIENT = HERE.parent / "01-orientation"
COORD = HERE.parent / "coordination"


def rows(path):
    with path.open(encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def write(path, records):
    with path.open("w", encoding="utf-8") as f:
        for record in records:
            print(json.dumps(record, ensure_ascii=False, separators=(",", ":"), allow_nan=False), file=f)


def table(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def split(phase):
    name = "development.csv" if phase == "development" else "reserve.csv"
    file = COORD / name
    hashes = dict(line.split()[::-1] for line in (COORD / "partition.sha256").read_text().splitlines())
    if hashlib.sha256(file.read_bytes()).hexdigest() != hashes[name]:
        raise ValueError(f"split changed: {name}")
    return {int(row["scan"]) for row in table(file)}


def release(phase):
    if phase == "development":
        folder = ORIENT / "development"
        required = [ORIENT / "development-ready.md"]
    elif phase == "extension":
        folder = ORIENT / "all"
        required = [HERE.parent / "05-validation/scored.md", ORIENT / "all-ready.md"]
    else:
        raise ValueError(phase)
    for path in required:
        if not path.is_file():
            raise SystemExit(f"waiting for {path}")
    allowed = split(phase)
    scans = {}
    for row in table(folder / "scans.csv"):
        n = int(row["scan"])
        if n not in allowed:
            if phase == "development":
                raise ValueError("unexpected development row")
            continue
        path = (ORIENT / row["source"]).resolve()
        if n in scans or ROOT / "images" not in path.parents:
            raise ValueError(n)
        scans[n] = dict(scan=n, yale_id=row["image_id"], source=str(path.relative_to(ROOT)),
                        width=int(row["width"]), height=int(row["height"]))
    if scans.keys() != allowed:
        raise ValueError("incomplete orientation table")
    regions = {}
    for row in table(folder / "regions.csv"):
        n = int(row["scan"])
        if n not in allowed:
            if phase == "development":
                raise ValueError("unexpected development region")
            continue
        scan = scans[n]
        if (row["id"] in regions or scan["yale_id"] != row["image_id"]
                or (ORIENT / row["source"]).resolve() != ROOT / scan["source"]):
            raise ValueError(row["id"])
        if row["state"] != "unexamined" and not (ORIENT / row["view"]).is_file():
            raise ValueError(f"missing view {row['id']}")
        regions[row["id"]] = row
    if not regions:
        raise ValueError("missing orientation regions")
    return scans, regions


def frame(scan):
    return [0, 0, scan["width"], scan["height"]]


def intersection(a, b):
    x, y, r, t = max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3])
    return [x, y, r, t] if x < r and y < t else None


def coverage(scan, reviews, processed):
    """Overlay source inspections on disjoint cores. Count an overlap just once."""
    bounds = frame(scan)
    for review in reviews:
        if (not inside(review["box"], bounds) or not review["reader"]
                or review["state"] not in {"inspected", "blank", "unresolved", "obscured"}):
            raise ValueError(review)
    for top in range(0, bounds[3], 512):
        for left in range(0, bounds[2], 512):
            core = [left, top, min(left+512, bounds[2]), min(top+512, bounds[3])]
            hits = [(intersection(core, row["box"]), row) for row in reviews]
            hits = [(box, row) for box, row in hits if box]
            xs = sorted({x for box in [core] + [b for b, _ in hits] for x in box[::2]})
            for x, r in zip(xs, xs[1:]):
                col = [(box, row) for box, row in hits if box[0] <= x < box[2]]
                ys = sorted({y for box in [core] + [b for b, _ in col] for y in box[1::2]})
                for y, b in zip(ys, ys[1:]):
                    seen = [row for box, row in col if box[1] <= y < box[3]]
                    states = {row["state"] for row in seen}
                    state = ("unexamined" if not seen else
                             next(iter(states)) if len(states) == 1 else "unresolved")
                    yield dict(id=f'c02-{scan["scan"]}-{x}-{y}-{r}-{b}', scan=scan["scan"],
                               yale_id=scan["yale_id"], source=scan["source"], box=[x, y, r, b],
                               processed=processed, state=state,
                               reader=sorted({row["reader"] for row in seen}))


def compare(sites, notes):
    grouped = {s["id"]: {} for s in sites}
    if len(grouped) != len(sites):
        raise ValueError("duplicate site")
    bounds = {s["id"]: s["context_box"] for s in sites}
    for row in notes:
        ident, reader = row["site_id"], row["reader"]
        dest = grouped[ident]
        gap = row["gap_px"]
        if (not reader or reader in dest or row["state"] not in
                {"present", "absent", "unclear", "unobservable"} or
                row["contact"] not in {"touch", "separated", "na", "unclear"} or
                not row["description"] or not row["alternative"] or
                any(type(v) is not int or v < 0 for v in row["slants"]) or
                (gap is not None and (len(gap) != 2 or not 0 <= gap[0] <= gap[1])) or
                any(not inside([x, y, x+1, y+1], bounds[ident]) for x, y in row["points"].values())):
            raise ValueError(row)
        dest[reader] = row
    negatives = defaultdict(list)
    result = []
    for site in sites:
        ident = site["id"]
        pool = (site["scan"], site["pool"], site["feature"], site["opportunity"])
        readers = sorted(grouped[ident])
        record = dict(site_id=ident, readers=readers, flags=[])
        if len(readers) < 2:
            record["flags"].append("unpaired")
        for key, name in (("state","states"), ("contact","contacts"), ("slants","slants"), ("gap_px","gaps")):
            values = [grouped[ident][reader][key] for reader in readers]
            record[name] = values
            if any(v != values[0] for v in values):
                record["flags"].append(name)
        if set(record["states"]) & {"unclear", "unobservable"} or "unclear" in record["contacts"]:
            record["flags"].append("uncertain")
        if len(readers) >= 2 and set(record["states"]) == {"absent"}:
            negatives[pool].append(site)
        result.append((site, pool, record))
    for site, pool, record in result:
        record["negative_ids"] = [
            other["id"] for other in negatives[pool]
            if not intersection(site["box"], other["box"]) and
            not (site["exposure_group"] and other["exposure_group"] == site["exposure_group"])
        ] if "present" in record["states"] else []
        yield record


def extract(out, scans):
    directory = out / "grid"
    directory.mkdir(parents=True, exist_ok=True)
    for scan in scans.values():
        with Image.open(ROOT / scan["source"]) as image:
            if list(image.size) != frame(scan)[2:]:
                raise ValueError(scan)
            counts = grid(image)
        np.savez_compressed(directory / f'{scan["scan"]:03}.npz', counts=counts, fields=FIELDS,
                            cell=CELL, size=frame(scan)[2:], yale_id=scan["yale_id"])


def report(out, scans, reviews):
    by_scan = defaultdict(list)
    for row in reviews:
        if row["scan"] not in scans:
            raise ValueError(row)
        by_scan[row["scan"]].append(row)
    summary, cells = [], []
    for n, scan in scans.items():
        processed = (out / "grid" / f"{n:03}.npz").is_file()
        areas = Counter()
        for row in coverage(scan, by_scan[n], processed):
            x, y, r, b = row["box"]
            areas[row["state"]] += (r-x) * (b-y)
            cells.append(row)
        if sum(areas.values()) != scan["width"] * scan["height"]:
            raise ValueError(scan)
        summary.append(dict(scan=n, area_px=areas, processed=processed))
    write(out / "coverage.jsonl", cells)
    write(out / "areas.jsonl", summary)


def annotate(out, scans, regions, sites, notes):
    grouped = defaultdict(list)
    for site in sites:
        scan = scans[site["scan"]]
        parent = regions[site["parent_id"]]
        if (int(parent["scan"]) != site["scan"] or
                scan["source"] != site["source"] or scan["yale_id"] != site["yale_id"] or
                not inside(site["context_box"], frame(scan)) or
                not inside(site["box"], site["context_box"]) or
                not all(site[key] for key in ("panel", "orientation_ref", "opportunity", "feature", "pool"))):
            raise ValueError(site)
        if "probes" in site:
            grouped[site["scan"]].append(site)
    comparisons = list(compare(sites, notes))
    probes = []
    for n, targets in grouped.items():
        with Image.open(ROOT / scans[n]["source"]) as image:
            probes.extend(diagnose(image, site) for site in targets)
    write(out / "measurements.jsonl", probes)
    write(out / "observations.jsonl", notes)
    write(out / "comparisons.jsonl", comparisons)


def demo():
    from controls import build
    out = HERE / "demo"
    out.mkdir(exist_ok=True)
    image, cases = build()
    path = out / "canvas.png"
    image.save(path)
    image.resize((1600, 864), Image.Resampling.NEAREST).save(out / "context4.png")
    scan = dict(scan=0, source=str(path.relative_to(ROOT)), yale_id="artificial",
                width=image.width, height=image.height)
    sites = []
    for i, case in enumerate(cases, 1):
        x, y, r, b = case["box"]
        probes = dict(paper=[x+3, y+3, x+12, y+12])
        if i <= 5 or i == 15:
            basis, feature = "horizontal bending down at right", "detail above horizontal"
            probes["cuts"] = [["y", 17], ["x", 32]]
            if 3 <= i <= 5:
                probes["bridge"] = [[29, 23, 36, 32], [32, 25], [32, 30]]
        elif i == 6:
            basis, feature = "horizontal at frame", "continuation beyond edge"
        elif i <= 8:
            basis, feature = "upright band", "short tilted lines"
            probes["cuts"] = [["y", k] for k in (24, 31, 38)]
        elif i <= 10:
            basis, feature = "right bend", "lower arm left of midpoint"
            probes["cuts"] = [["y", 44]]
        elif i <= 12:
            basis, feature = "intersection", "four arms meeting"
            probes["meeting"] = [[32, 29], [4, 8, 12]]
        else:
            basis, feature = "aligned horizontal", "visible break"
            probes["cuts"] = [["y", 29]]
        sites.append(dict(id=f"demo-{i:02}", parent_id="synthetic-band", scan=0,
                          source=scan["source"], yale_id=scan["yale_id"], panel="demo",
                          box=case["box"], context_box=frame(scan), ccw=0,
                          orientation_ref="artificial drawing axes", opportunity=basis,
                          pool=f"row-{y}", feature=feature, exposure_group=None, probes=probes))
    write(out / "sites.jsonl", sites)
    write(out / "constructions.jsonl", [dict(case, site_id=s["id"]) for case, s in zip(cases, sites)])
    extract(out, {0: scan})
    notes = rows(out / "a.jsonl") + rows(out / "b.jsonl")
    annotate(out, {0: scan}, {"synthetic-band": {"scan": 0}}, sites, notes)
    reviews = [dict(scan=0, box=s["box"], state="inspected", reader=reader)
               for s in sites for reader in ("A", "B")]
    report(out, {0: scan}, reviews)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("demo", "extract", "annotate", "locate"))
    parser.add_argument("--phase", choices=("development", "extension"), default="development")
    parser.add_argument("--pixel", nargs=3, metavar=("REGION", "COLUMN", "ROW"))
    args = parser.parse_args()
    if args.action == "demo":
        return demo()
    scans, regions = release(args.phase)
    out = HERE / args.phase
    if args.action == "locate":
        if not args.pixel:
            parser.error("locate requires --pixel REGION COLUMN ROW")
        ident, u, v = args.pixel
        p = original(regions[ident], int(u)+0.5, int(v)+0.5)
        print(json.dumps(dict(parent_id=ident, source_xy=p)))
        return
    if args.action == "extract":
        extract(out, scans)
    else:
        notes = [row for f in sorted((out / "readers").glob("*.jsonl")) for row in rows(f)]
        annotate(out, scans, regions, rows(out / "sites.jsonl"), notes)
    reviews = out / "reviews.jsonl"
    report(out, scans, rows(reviews) if reviews.exists() else [])


if __name__ == "__main__":
    main()

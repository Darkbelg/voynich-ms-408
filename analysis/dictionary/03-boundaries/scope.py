"""Development only. Check frame and region bookkeeping separately from close reading."""
import csv
from hashlib import sha256
from pathlib import Path


def assignments():
    root = Path(__file__).resolve().parent.parent / "coordination"
    table = root / "development.csv"
    locked = dict(line.split()[::-1] for line in (root / "partition.sha256").read_text().splitlines())
    if sha256(table.read_bytes()).hexdigest() != locked[table.name]:
        raise ValueError("development assignment changed")
    frames = {}
    with table.open(newline="") as stream:
        for row in csv.DictReader(stream):
            frames.setdefault(int(row["scan"]), []).append(row)
    return frames


def outstanding(frames, scans, regions, coverage):
    """Report unaccounted full scans and regions. No inference about pixels within them."""
    parents, seen = {}, set()
    for rows, full in [(scans, True), (regions, False)]:
        for r in rows:
            scan, image, key = int(r["scan"]), r["image_id"], r["id"]
            if scan not in frames or key in parents or (full and scan in seen):
                raise ValueError("duplicate or out-of-scope source")
            if full:
                seen.add(scan)
            elif parents.get(r["parent_id"]) != (scan, image) or r["parent_id"] not in full_ids:
                raise ValueError("region and frame disagree")
            parents[key] = scan, image
        if full:
            full_ids = set(parents)
    pending = set(parents)
    for row in coverage:
        key = row["parent_id"]
        if parents.get(key) != (int(row["scan"]), row["image_id"]):
            raise ValueError("coverage and source disagree")
        if row["state"] not in {"unexamined", "obscured", "blank", "unresolved", "inspected"}:
            raise ValueError("unknown state")
        if not (row["reason"] and row["method"] and row["evidence"]):
            raise ValueError("missing basis")
        pending.discard(key)
    return sorted(set(frames)-seen), sorted(pending)


if __name__ == "__main__":
    frames = assignments()
    print(len(frames), "development frames,", sum(map(len, frames.values())), "navigation areas")

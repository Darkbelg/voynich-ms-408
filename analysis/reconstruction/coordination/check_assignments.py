"""Check paired scan assignments against the public release without opening any readings."""
import csv
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parents[1]
def rows(source):
    with source.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))

dev = {int(r["scan"]) for r in rows(root / "10-checks/split.csv") if r["split"] == "development"}
limits = [(1, 60), (61, 104), (105, 134), (135, 158), (159, 182), (183, 213)]
total = Counter()
for team, (lo, hi) in enumerate(limits, 1):
    path, = root.glob(f"{team:02d}-*/assignment.csv")
    records = rows(path)
    assert {int(r["reader"]) for r in records} == set(range(1, 11)), path
    sequences = {}
    for reader in range(1, 11):
        parts = sorted((int(r["position"]), int(r["scan"])) for r in records if int(r["reader"]) == reader)
        assert len({pos for pos, _ in parts}) == len(parts), (path, reader)
        sequences[reader] = [scan for _, scan in parts]
    for odd in range(1, 11, 2):
        assert sequences[odd] == sequences[odd+1][::-1], (path, odd, sequences[odd], sequences[odd+1])
    counts = Counter(int(r["scan"]) for r in records)
    assert counts == Counter({n:2 for n in range(lo, hi+1) if n in dev}), (path, counts)
    total.update(counts)
    print(f"{path.parent.name} · 5 pairs · {len(counts)} development scans")
assert total == Counter({n:2 for n in dev})
print(f"Verified the assignment lists for 60 readers, {len(total)} development scans and no reserved scans. Reading completion is checked separately.")


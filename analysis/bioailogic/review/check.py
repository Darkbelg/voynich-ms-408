"""Exploratory follow-up with BioAILogic's exact inclusion rules and original bytes."""
from collections import defaultdict
from pathlib import Path
import csv
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "originals/plants"))
from study import compare, read
from extra import expand
from geometry import boxes, locate, scan_index


def table(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


inputs = ROOT / "inputs"
groups = read(inputs)
expand(inputs, groups)
pictures, lookup = boxes(inputs / "register.json.gz")
visible, mapped = locate(groups["shared"], pictures, lookup, dict(scan_index(inputs / "scans", pictures)))
assert len(visible) == 283
shared = [r for r in groups["shared"] if r["substantial"]]
for r in shared:
    r["either"] = r["yg"] + r["bare"]

# Use the same pooled effect, position strata and leaf bootstrap for the joint outcome.
for label, cohort in [("screened", mapped), ("shared", shared)]:
    for row in compare(cohort, "shared", label, "space", ["page", "third"], ["yg", "bare", "either"]):
        print(label, row["measure"], f'{row["hits"]}/{row["gaps"]}', "weighted control", row["control_rate"],
              "difference", row["difference"], "95% interval", row["low"], row["high"])

# Require both flanking strings. Change only the first y of the right string in a lookup key.
spaces = defaultdict(list)
for r in shared:
    if r["kind"] == "space":
        spaces[r["group"], r["left"], r["right"]].append(r)
for kind in ["gap", "space"]:
    candidates = [r for r in shared if r["kind"] == kind and r["yg"] and len(r["right"]) >= 3]
    print(kind, len(candidates), "eligible y + tall starts")
    for r in candidates:
        for alt in spaces[r["group"], r["left"], r["right"][1:]]:
            if r["leaf"] != alt["leaf"]:
                print(" ", r["group"], r["locus"], r["left"], r["right"], "vs",
                      alt["locus"], alt["left"], alt["right"])

# Compare the actual sample against a prior study, without conflating the questions tested.
prior = ROOT / "review/bouchard/2026-12-14-autour-des-tiges/resultats/03-sites/group-sites.csv"
earlier = [r for r in table(prior) if r["category"] == "isolated"]
for label, cohort in [("shared", shared), ("screened", mapped)]:
    keys = {(r["locus"], r["left"], r["right"]) for r in cohort if r["kind"] == "gap"}
    hits = sum((r["locus"], r["left"], r["right"]) in keys for r in earlier)
    print(label, "exact row and flank matches among Bouchard isolated cases", hits, "/", len(earlier))

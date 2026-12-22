"""Reassign the earlier eleven ingredient lists to sixteen inscribed canister contexts."""
import csv, hashlib, itertools
from pathlib import Path
here = Path(__file__).resolve().parent
old = here.parents[1] / "reproductive-tests" / "05-recipes"

def read(path, separator=","):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter=separator))

def table(name, rows):
    with (here / name).open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

bands = {int(r["drawing"]): r["row"] for r in read(old / "rows.csv")}
groups = {}
for r in read(here.parents[1]/"vessel-comparison"/"identification"/"rows.tsv","\t"):
    lim = list(map(int, r["plants"].split("-")))
    groups[r["canister"]] = [n for n in bands if lim[0] <= n <= lim[-1]]
drawings = list(itertools.chain.from_iterable(groups.values()))
assert len(groups) == 16 and len(drawings) == len(set(drawings)) == 78
assert len({bands[i] for i in drawings}) == 19
recipes = {}
for line in (old / "cases.txt").read_text().splitlines()[:11]:
    name, *terms = line.split()
    recipes[name] = set(terms) - {";", "?"}
hits = read(old / "hits.csv")
atlas = read(here.parents[2] / "Historical plant matches.csv")
evidence = []
for mode in ("lead", "both", "wide"):
    candidates = {n: set() for n in drawings}
    for r in hits:
        if r["mode"] != mode or not r["position"].startswith("#"):
            continue
        n = int(r["position"][1:])
        if n in candidates:
            row = atlas[int(r["line"]) - 2]
            assert row["Taxon"] == r["taxon"] and row["Position"] == r["position"]
            candidates[n].add(r["ingredient"])
    for name, terms in recipes.items():
        for jar, items in groups.items():
            found = [(n, key) for n in items for key in sorted(terms & candidates[n])]
            two = any(n != m and a != b for (n,a),(m,b) in itertools.combinations(found,2))
            evidence.append(dict(mode=mode, list=name, canister=jar,
                                 old_bands=" ".join(sorted({bands[n] for n in items})),
                                 drawings=" ".join(map(str, items)),
                                 hits=" ".join(f"{n}={k}" for n, k in found),
                                 two_distinct=int(two)))
assert not any(r['two_distinct'] for r in evidence)
table("comparisons.tsv", evidence)
sources = []
for line, r in enumerate(read(old / "sources.csv"), 2):
    if line not in {2,3,344,352,377,392,393,395,397,638,653}:
        continue
    src = old / r["path"]
    status = "missing here"
    if src.is_file():
        assert hashlib.sha256(src.read_bytes()).hexdigest() == r["sha256"]
        status = "verified"
    sources.append(dict(register_line=line, status=status, **r))
table("sources.tsv", sources)

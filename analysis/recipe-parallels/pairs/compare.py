"""Ordered recurrences on f99r. No use of Voynich species proposals."""
import csv
import hashlib
import re
from itertools import combinations, groupby, product
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
inputs = []

def read(path):
    inputs.append(path)
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))

def write(name, header, rows):
    with (HERE / name).open("w", encoding="utf-8", newline="") as stream:
        out = csv.writer(stream, delimiter="\t", lineterminator="\n")
        out.writerow(header.split())
        out.writerows(rows)

# Confirm positions without examining any taxonomic fields.
slots = read(BASE / "formulas/slots.tsv")
counts = read(BASE / "reader-a/counts.tsv")
tiers = read(BASE / "reader-b/tiers.tsv")
for jar, drawings in [(19, range(68, 80)), (20, range(80, 87)), (21, range(87, 94))]:
    assert [(int(s["slot"]), int(s["drawing"])) for s in slots
            if int(s["canister"]) == jar] == list(enumerate(drawings, 1))
    assert [int(r["drawings"]) for r in counts if int(r["canister"]) == jar] == [len(drawings)]
    assert sum(int(r["count"]) for r in tiers if int(r["vessel"]) == jar) == len(drawings)

def fields(r, field, count):
    terms = tuple(x.strip().casefold().replace("’", "'") for x in r[field].split(" + ") if x.strip())
    assert len(terms) == int(r[count]), (r["id"], field, terms)
    return terms

# Same prescription, cross-reference or related witnesses. Kept in the raw run.
families = [
    ["roots-01", "roots-19"], ["roots-04", "roots-05", "roots-09"],
    ["roots-16", "roots-17", "roots-18", "roots-20"],
    ["trotula-12", "trotula-13"], ["trotula-24", "trotula-25"]
]
family = {k: g[0] for g in families for k in g}
work, whole, plants, lookup = {}, {}, {}, []
for path in sorted(BASE.glob("*/recipes.tsv")):
    for line, r in enumerate(read(path), 2):
        k = r["id"]
        assert k not in work, k
        work[k] = r["work"]
        whole[k] = fields(r, "english", "n_all")
        plants[k] = fields(r, "botanical", "n_botanical")
        if {len(whole[k]),len(plants[k])} & {6, 7, 12}:
            lookup.append((k, f"../{path.parent.name}/recipes.tsv#L{line}", work[k],
                           r["location"], len(whole[k]), len(plants[k]),
                           f"../{path.parent.name}/{r['local']}", r["url"]))
write("locations.tsv", "id input work location n_all n_botanical offline url", lookup)

# Raw S1 order also includes subgroups, untranslated and non-prescription records.
raw = {}
entries = read(BASE / "english/entries.tsv")
for n, (_, group) in enumerate(groupby(entries, key=lambda r:r["chapter_id"]), 1):
    k = f"english-{n:03}"
    raw[k] = tuple(r["ingredient"] for r in group)
    work.setdefault(k, "Lylye of Medicynes")
    if k in whole:
        assert len(raw[k]) == len(whole[k])

def blunt(term):
    """Deliberately lose selected part/preparation words for sensitivity only."""
    term = re.sub(r"\s*(?:\(\?\)|\?|\(root\?\))$", "", term)
    return re.sub(r" (?:roots? bark|roots?|leaf|leaves|flowers?|seeds?|rind|juice|oil|resin|flour|cones?|water)$", "", term)

def series_id(k):
    return int(k[8:]) if re.fullmatch("english-[0-9]+", k) else None

def measure(a, x, b, y, twelves):
    joins = {(i,j) for i,u in enumerate(x,1) for j,v in enumerate(y,1) if u == v}
    required = {(1,1),(4,4 if len(y)==7 else 3)}
    target = required <= joins
    two = target and x[0] != x[3]
    exact = two and joins == required
    earlier = []
    if two and len(y)==7:
        for i,j in [(a,b),(b,a)]:
            fifth = y[4] if j==b else x[4]
            earlier.extend(f"{k}/{i}/{j}" for k,l in twelves.items() if l[10]==fifth)
    same = work[a] == work[b]
    xno, yno = series_id(a), series_id(b)
    adjacent = xno is not None and yno is not None and yno==xno+1
    shared = set(x) & set(y)
    # Number of combinations of 2 different names shared in specifically
    # chosen, ordered positions if both lists were independently permuted.
    multiplicities = [x.count(u)*y.count(u) for u in shared]
    ways = sum(multiplicities)**2 - sum(m*m for m in multiplicities)
    tied = [(i,j) for i,j in combinations(range(1,8),2)
            if (i,i) in joins and (j,j) in joins and x[i-1]!=x[j-1]]
    return dict(same=same, adjacent=adjacent, first=(1,1) in joins,
                fourth=(4,len(y)-3) in joins, two_anywhere=len(shared)>=2,
                repeat=target, distinct=two, only_two=exact,
                reversed=len(y)==7 and {(7,7),(4,4)}<=joins and x[6]!=x[3],
                extra_check=bool(earlier), tied=tied, ways=ways,
                detail=(a, b, int(same), int(adjacent), int(family.get(a,a)==family.get(b,b)),
                        len(shared), int(x==y), int(two), int(exact),
                        " | ".join(f"{i}>{j} {x[i-1]}" for i,j in sorted(joins)),
                        " ".join(earlier)))

summary, cases, positions = [], [], []
def test(mode, data, width):
    by_length = lambda n: {k:x for k,x in data.items() if len(x)==n}
    seven, other, twelves = by_length(7), by_length(width), by_length(12)
    pairs = combinations(seven,2) if width==7 else product(seven,other)
    results = [measure(a,seven[a],b,other[b],twelves) for a,b in pairs]
    if width == 7:
        for i,j in combinations(range(1,8),2):
            hits = [r for r in results if (i,j) in r["tied"]]
            positions.append((mode,i,j,len(hits)," ".join(f"{r['detail'][0]}/{r['detail'][1]}" for r in hits)))
            if (i,j)==(1,4):
                assert len(hits)==sum(r["distinct"] for r in results)
    for r in results:
        # All positive or partial positional hits, also any two distinct shared names.
        if r["first"] or r["fourth"] or r["two_anywhere"]:
            cases.append((mode, width, *r["detail"]))
    summary.append((mode, len(seven), width, len(other), len(twelves), len(results),
                    *(sum(r[key] for r in results) for key in
                      "first fourth two_anywhere repeat distinct only_two reversed extra_check same".split()),
                    sum(r["distinct"] and r["same"] for r in results),
                    sum(r["adjacent"] for r in results),
                    sum(r["adjacent"] and r["distinct"] for r in results),
                    round(sum(r["ways"] for r in results)/(7*6*width*(width-1)),4)))

for label, d in [("botanical",plants),("whole",whole),
                 ("all_botanical",{k:x for k,x in whole.items() if x==plants[k]}),
                 ("S1_raw",raw),
                 ("parts_dropped",{k:tuple(map(blunt,x)) for k,x in plants.items()})]:
    test(label,d,7)
    if label in ("botanical","whole","all_botanical"):
        test(label,d,6)
    if label in ("botanical","whole","parts_dropped"):
        # Retain the first eligible member of each named family or identical list.
        seen, reduced = set(), {}
        for k,x in d.items():
            f = (len(x), family.get(k,k))
            if f not in seen and x not in seen:
                reduced[k] = x
            seen.update([f,x])
        test(label+"_reduced",reduced,7)

write("counts.tsv", "mode n7 width n_other n12 pairs first fourth two_anywhere repeat distinct only_two reversed extra_check same_work same_distinct S1_adjacent S1_adjacent_distinct expected_random_order", summary)
write("positions.tsv", "mode i j distinct pairs", positions)
write("matches.tsv", "mode width a b same_work S1_adjacent family shared_distinct identical_list distinct only_two joins J19_J20_J21", cases)
write("inputs.tsv", "input sha256", [(f"../{p.relative_to(BASE)}",hashlib.sha256(p.read_bytes()).hexdigest()) for p in inputs])
print(len(whole), "formula rows.", len(raw), "S1 groups.")
print((HERE/"counts.tsv").read_text())

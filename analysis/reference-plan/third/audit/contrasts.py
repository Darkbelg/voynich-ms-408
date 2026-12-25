"""Audit the earlier list for the *same* six-position form after exactly the same run."""
import csv
from collections import defaultdict, Counter
from pathlib import Path
here = Path(__file__).resolve().parent
a = here.parents[2]
current = a / "dictionary/10-review/visual/symbols/current"

def read(path):
    with path.open() as f:
        yield from csv.DictReader(f, delimiter="\t")

# The original straight-row list allows trials and crossings. Restrict to indexed
# cuts, exact whole words side by side in one segment and a preceding final curl.
old = {r["ink"]:n for n, r in enumerate(read(a/"translation/grammar/preceding.tsv"), 2)
       if r["division"]=="index" and r["drawing"]=="234" and r["last"]=="G75"}
book = list(read(current/"words.tsv"))
locs = defaultdict(list)
for r in read(current/"locations.tsv"):
    locs[r["word"]].append(r)
keys = {r["code"] for r in read(current/"key.tsv")}
held = {r["ink"] for r in read(current/"held.tsv")}

def seq(k, detailed=False):
    return tuple((r["code"],r["slants"]) + ((r["variant"],r["return_variant"],r["contact"]) if detailed else ()) for r in locs[k])

base = seq("18210101")
assert len(base)==6
pairs = []
for prev, right in zip(book,book[1:]):
    if right["ink"] not in old: continue
    l, r = prev["word"], right["word"]
    assert prev["scan"]==right["scan"] and prev["segment"]==right["segment"]
    assert seq(l)[-1][0]=="G75"
    tri = int(seq(r)[0][0]=="G1")
    assert seq(r)[tri:]==base
    assert all(x["code"] in keys and x["ink"] not in held and x["tentative"]=="0"
               for x in locs[l]+locs[r])
    pairs.append((prev,right,tri))
assert len(pairs)==len(old)

def contrast(p, details=False):
    left,right,t=p
    return (seq(left['word'], details), seq(right['word'], details)[t:])

def same(p, details=False):
    return [q for q in pairs if contrast(q, details)==contrast(p, details) and p[2]!=q[2]]

def leads(p, detail):
    return " ".join(q[1]["word"] for q in same(p,detail))

with (here/"sites.tsv").open('w') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow("previous_table_line scan left right left_ink right_ink G1 middle_gap before middle after left_box right_box other_base_right other_detailed_right".split())
    for p in pairs:
        left,right,t=p
        gap = int(right["box"].split()[0])-int(left["box"].split()[2])
        w.writerow([old[right["ink"]],right["scan"],left["word"],right["word"],left["ink"],right["ink"],t,gap,
                    left["before"],right["before"],right["after"],left["box"],right["box"],leads(p,False),leads(p,True)])
print(len(pairs), Counter(p[2] for p in pairs))
for detailed in False,True:
    groups = defaultdict(list)
    for p in pairs:
        groups[contrast(p,detailed)].append(p)
    print("details",detailed,"distinct",len(groups),"repeated",sum(len(v)>1 for v in groups.values()),"both",sum(len(set(p[2] for p in v))>1 for v in groups.values()))
firm = [p for p in pairs if p[0]["before"] in ("start","clear")
        and p[1]["before"]=="clear" and p[1]["after"] in ("clear","end")]
for detail in (False, True):
    counts=Counter(contrast(p,detail) for p in firm)
    print("firm",len(firm),"details",detail,"repeated",sum(n>1 for n in counts.values()))

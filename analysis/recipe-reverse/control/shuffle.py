"""Negative controls for reverse inclusion. Python 3 standard library."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
from math import comb, prod
from pathlib import Path
import csv
import hashlib
import random

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[2]
BASE = PROJECT / "analysis/recipe-parallels"
TEST = BASE / "test"
N = 20_000
SEED = 4081006251
hashes = {}

def rows(path):
    hashes[str(path.relative_to(PROJECT))] = hashlib.sha256(path.read_bytes()).hexdigest()
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))

def write(name, columns, records):
    with (HERE/name).open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(columns.split())
        writer.writerows(records)

for r in rows(TEST / "inputs.tsv"):
    assert hashlib.sha256((PROJECT / r["project_path"]).read_bytes()).hexdigest()==r["sha256"]
info = {r["id"]:r for r in rows(TEST / "lists.tsv")}
gloss = {r["term"]:r for r in rows(TEST / "terms.tsv")}
recipes = {}
for path in sorted(BASE.glob("*/recipes.tsv")):
    for line, r in enumerate(rows(path),2):
        k = r["id"]
        assert info[k]["source"]==path.parent.name and int(info[k]["source_row"])==line
        if info[k]["complete"]=="yes" and int(info[k]["n_botanical"])>=2:
            recipes[k] = r["botanical"].split(" + ")
            assert len(recipes[k])==int(info[k]["n_botanical"])
assert len(info)==392 and len(recipes)==287 and sum(map(len,recipes.values()))==2109
slots = [r for r in rows(BASE / "formulas/slots.tsv") if r["drawing"]]
by_jar = defaultdict(list)
for i,r in enumerate(slots):
    by_jar[int(r["canister"])].append(i)
jars = {j:tuple(idx) for j,idx in by_jar.items() if len(idx)>1}
assert len(slots)==227 and len(jars)==40 and sum(map(len,jars.values()))==223
all_idx = list(range(len(slots)))
ids = tuple(recipes)
omit = {"salerno-12a","salerno-12b"}
assert omit <= recipes.keys()
rules = ("pooled","distinct_keys","single_list","without_12ab","equal_botanical_count")

def inject(edges):
    """Can each drawing use its own entry? Use augmenting paths for ties."""
    if len(edges)==2:
        a,b = edges
        return bool(a and b and (len(a)>1 or len(b)>1 or a[0]!=b[0]))
    taken = {}
    def place(i, seen):
        for v in edges[i]:
            if v in seen:
                continue
            seen.add(v)
            if v not in taken or place(taken[v], seen):
                taken[v]=i
                return True
        return False
    return all(place(i,set()) for i in sorted(range(len(edges)),key=lambda i:len(edges[i])))

assert inject([[1,2],[1],[2,3]]) and not inject([[1],[1],[2,3]])

def classifier(mode):
    # A bit for each recipe providing at least one candidate for this slot.
    entries = defaultdict(list)
    for n,k in enumerate(ids):
        for p,term in enumerate(recipes[k]):
            g = gloss[term]
            for taxon in filter(None,g["loose" if mode=="loose" else "exact"].split("|")):
                entries[taxon].append((n,p,g["key"]))
    masks, edges, keys = [], [], []
    for r in slots:
        taxa = [r["atlas"]] if mode=="lead" else [r["atlas"],r["alternative"]]
        possible = defaultdict(set)
        labels = set()
        for taxon in taxa:
            for n,p,key in entries[taxon]:
                possible[n].add(p)
                labels.add(key)
        masks.append(sum(1<<n for n in possible))
        edges.append({n:tuple(sorted(pp)) for n,pp in possible.items()})
        keys.append(tuple(sorted(labels)))

    @lru_cache(maxsize=60000)
    def score(index):
        # Called only if pooled coverage is possible. Count a jar at most
        # once even if identical or alternative recipes cover all slots.
        mask = masks[index[0]]
        for i in index[1:]:
            mask &= masks[i]
        hits = []
        while mask:
            bit = mask & -mask
            n = bit.bit_length()-1
            if inject([edges[i][n] for i in index]):
                hits.append(ids[n])
            mask ^= bit
        return (True,inject([keys[i] for i in index]),bool(hits),
                any(k not in omit for k in hits),
                any(len(recipes[k])==len(index) for k in hits)),tuple(hits)

    return masks, score

def strata(scheme,masks):
    groups = defaultdict(list)
    where = {}
    for i,r in enumerate(slots):
        singleton = len(by_jar[int(r["canister"])])==1
        if scheme.endswith("223") and singleton:
            continue
        if scheme=="any_223":
            key = ("all",)
        else:
            area = r["drawing_panel"] if scheme=="panel_parts_227" else (
                "88-89" if int(r["scan"])<175 else "99-102")
            key = (area,r["recorded_parts"])
            if scheme=="keep_coverage_223":
                key += ("covered" if masks[i] else "uncovered",)
        groups[key].append(i)
        where[i]=key
    return groups,where

def exact_checks(groups,where,masks,score):
    # Marginal pooled probabilities by hypergeometric sampling without
    # replacement. Enumerate every admissible allocation to a 2-slot jar.
    covered = {key:sum(bool(masks[i]) for i in group) for key,group in groups.items()}
    for j,idx in jars.items():
        required = Counter(where[i] for i in idx)
        p = prod(comb(covered[b],k)/comb(len(groups[b]),k) for b,k in required.items())
        p2 = ""
        if len(idx)==2:
            pairs = 0
            hits = 0
            for a,b in product(*(groups[where[i]] for i in idx)):
                if a==b:
                    continue
                pairs += 1
                if masks[a]&masks[b] and score(tuple(sorted((a,b))))[0][2]:
                    hits += 1
            p2 = hits/pairs
        yield j,len(idx),p,p2

summary, checks, frequency, observed, strata_rows = [],[],[],[],[]
# Verify the observed matches against the earlier calculation without
# inheriting its assignments when shuffling.
earlier = set()
for r in rows(TEST / "comparisons.tsv"):
    j = int(r["canister"])
    if r["recipe"] in recipes and r["variant"]=="main" and j in jars and int(r["matched"])==len(jars[j]):
        earlier.add((r["mode"],j,r["recipe"]))
for mode in ("both","lead","loose"):
    masks,score = classifier(mode)
    found = [[] for _ in rules]
    for j,idx in jars.items():
        if all(masks[i] for i in idx):
            result,hits = score(idx)
            observed.append((mode,j," ".join(slots[i]["drawing"] for i in idx),
                             *map(int,result)," ".join(hits)))
            for row,yes in zip(found,result):
                if yes:
                    row.append(j)
    if mode=="both":
        assert found[0]==[9,24,38] and found[2]==[38] and not found[3]
    assert not found[4]
    for offset,scheme in enumerate(("section_parts_223","any_223","section_parts_227","panel_parts_227",
                                    "keep_coverage_223")):
        seed = SEED + offset
        rng = random.Random(seed)
        groups,where = strata(scheme,masks)
        check = list(exact_checks(groups,where,masks,score))
        analytic = sum(r[2] for r in check)
        analytic2 = sum(r[3] for r in check if r[1]==2)
        for key,indices in groups.items():
            strata_rows.append((mode,scheme,"/".join(key),len(indices),sum(bool(masks[i]) for i in indices)))
        blocks = [(idx,idx.copy()) for idx in groups.values() if len(idx)>1]
        arrangement = all_idx.copy()
        hist = [Counter() for _ in rules]
        jar_hits = {j:[0]*len(rules) for j in jars}
        for rep in range(N):
            for positions,values in blocks:
                rng.shuffle(values)
                for pos,v in zip(positions,values):
                    arrangement[pos]=v
            total = [0]*len(rules)
            for j,idx in jars.items():
                for p in idx:
                    if not masks[arrangement[p]]:
                        break
                else:
                    flags,_ = score(tuple(sorted(arrangement[p] for p in idx)))
                    for n,yes in enumerate(flags):
                        if yes:
                            total[n] += 1
                            jar_hits[j][n] += 1
            for r,t in zip(hist,total):
                r[t] += 1
        for j,size,pooled,pair in check:
            checks.append((mode,scheme,j,size,round(pooled,8),round(pair,8) if size==2 else "",
                           *(round(h/N,6) for h in jar_hits[j])))
        for n,(rule,count) in enumerate(zip(rules,hist)):
            obs = len(found[n])
            mean = sum(t*c for t,c in count.items())/N
            ge = sum(c for t,c in count.items() if t>=obs)
            summary.append((mode,scheme,rule," ".join(map(str,found[n])),obs,seed,N,round(mean,6),
                            count[0],N-count[0],ge,round(ge/N,6) if obs else ""))
            frequency.extend((mode,scheme,rule,t,count[t]) for t in range(max(count)+1))
            if n==0:
                assert abs(analytic-mean)<0.1
                if scheme=="keep_coverage_223":
                    assert count[obs]==N
            if n==2:
                assert abs(analytic2-sum(jar_hits[j][2] for j in jars if len(jars[j])==2)/N)<0.05
        print(mode,scheme,"pooled expectation",round(analytic,3),"single list two-slot expectation",round(analytic2,3),flush=True)

assert earlier=={(r[0],r[1],k) for r in observed for k in r[-1].split()}
write("results.tsv","mode shuffle criterion jars n_observed seed runs mean zero positive at_least_observed fraction_if_observed",summary)
write("histograms.tsv","mode shuffle criterion count runs",frequency)
write("observed.tsv","mode jar drawings "+" ".join(rules)+" recipes",observed)
write("per_jar.tsv","mode shuffle jar slots pooled_exact single_list_exact_for_2 "+" ".join(rules),checks)
write("strata.tsv","mode shuffle stratum slots covered",strata_rows)
write("inputs.tsv","project_path sha256",hashes.items())

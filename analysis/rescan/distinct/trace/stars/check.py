"""Co-occurrence of two distinct whole groups from one large-plant panel."""
import csv
import io
import json
import random
import subprocess
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
A = HERE.parents[3]
C = A / 'dictionary/10-review/visual/symbols/current'
S = A / 'rescan/shared'


def rows(path):
    with path.open(newline='') as f:
        yield from csv.DictReader(f, delimiter='\t')


def save(name, header, data):
    with (HERE / (name + '.tsv')).open('w', newline='') as f:
        out = csv.writer(f, delimiter='\t', lineterminator='\n')
        out.writerow(header.split())
        out.writerows(data)


def firm(r):
    return r['before'] in ('clear', 'start') and r['after'] in ('clear', 'end')


def describe(w):
    loc = marks[w]
    bounds = [fn(int(m[i]) for m in loc) for i, fn in enumerate([min,min,max,max], 14)]
    return [w, ' '.join(m[1] + ('.' + m[5] if m[5] else '') for m in loc),
            ' '.join(map(str, bounds)), int(firm(runs[w]))]


# The existing projection uses the current visual book's inventory.cjs.
raw = subprocess.check_output(['node', S / 'inventory.cjs'], text=True)
marks = defaultdict(list)
for m in csv.reader(io.StringIO(raw), delimiter='\t', quoting=csv.QUOTE_NONE):
    marks[m[2]].append(m)
panels = {(r['scan'], r['panel']): r['folio'] for r in rows(S / 'panels.tsv') if r['section'] == 'H'}
held = {r['word'] for r in rows(C / 'held.tsv')}
codes = {r['code'] for r in rows(C / 'key.tsv')}
runs, keys = {}, {}
plant, elsewhere = defaultdict(list), set()
for r in rows(C / 'words.tsv'):
    w = r['word']
    ms = marks[w]
    if r['register'] != 'leaf' or int(r['segment']) >= 900 or r['status'] != 'comparable' or len(ms) < 2:
        continue
    assert [m[1] for m in ms] == r['ink'].split() and w not in held
    assert all(m[7] in codes and m[6] == 'form' and m[12] == '0' for m in ms)
    runs[w] = r
    k = keys[w] = tuple((m[7], m[8]) for m in ms)
    p = panels.get((r['scan'], ms[0][4]))
    if p:
        plant[k].append((p,w))
    else:
        elsewhere.add(k)
owner = {k: v[0][0] for k,v in plant.items() if k in elsewhere and len(set(p for p,w in v)) == 1}
assert len(owner) == 581 and len(runs) == 35812
layout = json.loads((A / 'parallel/lines/map.js').read_text().removeprefix('const lineMap=').rstrip(';\n'))
entries = {}
for r in rows(A / 'sentences/intervals.tsv'):
    if r['rule'] != 'excess' or r['sample'] not in ('fit', 'check'):
        continue
    s, f, l = map(int, (r['scan'],r['start'],r['end']))
    if s == 199 and f <= 10 <= l:
        continue
    ws = [str(w) for line in range(f,l+1) for w in layout[str(s)]['rows'][str(line)]]
    entries[(r['sample'], s, f, l)] = ws
assert Counter(e[0] for e in entries) == {'fit':147,'check':108}
assert len(set(w for ws in entries.values() for w in ws)) == sum(map(len,entries.values()))

matches, allpairs, events = [], [], defaultdict(list)
for e, ws in entries.items():
    for i,w in enumerate(ws):
        k = keys.get(w)
        if k not in owner:
            continue
        p = owner[k]
        firm_plant = [v for _,v in plant[k] if firm(runs[v])]
        source = (firm_plant or [plant[k][0][1]])[0]
        both = bool(firm_plant) and firm(runs[w])
        events[e].append((i,w,k,p,both))
        matches.append([*e,i+1,p,*describe(source),*describe(w)])
    for a,b in combinations(events[e],2):
        i,w,k,p,t = a
        j,v,h,q,u = b
        if p == q:
            allpairs.append([*e,p,int(k != h),j-i,int(t and u),w,v,plant[k][0][1],plant[h][0][1]])
save('sites','sample scan first last position panel plant_run plant_ink plant_box plant_firm star_run star_ink star_box star_firm', matches)
save('pairs','sample scan first last panel different distance firm star_a star_b plant_a plant_b', allpairs)
print('Different types', [r for r in allpairs if r[5]], flush=True)
print('distinct starred matches, plant panels, firm types',
      len(set(r[6] for r in matches)), len(set(r[5] for r in matches)),
      len(set(r[6] for r in matches if r[9] and r[13])))

# For each scan, candidate slots stay at their real positions. Count every
# unordered pair whose labels share a panel but differ in group identity.
def compare(sample, strict):
    rng = random.Random(408)
    by_scan = defaultdict(list)
    for e, tokens in events.items():
        if e[0] == sample:
            for i,w,k,p,both in tokens:
                if not strict or both:
                    by_scan[e[1]].append((e[2],i,k,p))
    total, same, adjacent, opportunities = 0,0,0,0
    sim = [0]*10000
    expected = 0
    # Additional control: keep all instances of each repeated type together.
    # Only types with equal frequencies on this scan exchange their positions.
    grouped = [0]*len(sim)
    control = random.Random(409)
    for s, tokens in by_scan.items():
        entry = [a[0] for a in tokens]
        slots = list(range(len(tokens)))
        possible = []
        for i,j in combinations(slots,2):
            a,x,k,p = tokens[i]
            b,y,h,q = tokens[j]
            if p != q:
                continue
            if k == h:
                same += a == b
                continue
            possible.append((i,j))
            if a == b:
                total += 1
                adjacent += y == x+1
        opportunities += len(possible)
        if possible:
            expected += len(possible) * sum(v*(v-1) for v in Counter(entry).values()) / (len(entry)*(len(entry)-1))
            physical = entry[:]
            loc = defaultdict(list)
            for idx, (_,_,k,_) in enumerate(tokens):
                loc[k].append(idx)
            sizes = defaultdict(list)
            for places in loc.values():
                sizes[len(places)].append(places)
            for trial in range(len(sim)):
                rng.shuffle(entry)
                sim[trial] += sum(entry[i] == entry[j] for i,j in possible)
                perm = slots[:]
                for block in sizes.values():
                    if len(block)>1:
                        choices = block[:]
                        control.shuffle(choices)
                        for old,new in zip(block,choices):
                            for i,j in zip(old,new):
                                perm[i]=j
                grouped[trial] += sum(physical[perm[i]] == physical[perm[j]] for i,j in possible)
    n = sum(len(v) for v in by_scan.values())
    types = {x[2] for v in by_scan.values() for x in v}
    passages = [e for e in entries if e[0] == sample]
    occupied = sum(any(not strict or a[4] for a in events[e]) for e in passages)
    return [sample, 'firm' if strict else 'all',len(passages),occupied,n,len(types),opportunities,total,
            adjacent,same,mean(sim),sorted(sim)[9499],sum(x >= total for x in sim),len(sim),
            round(expected,5),mean(grouped),sum(x >= total for x in grouped)]


summary = [compare(sample,strict) for strict in (False,True) for sample in ('fit','check')]
save('counts','sample rule entries with_hits hits types possible_same_scan pairs adjacent same_type mean_shuffled p95 at_least trials expected grouped_mean grouped_at_least',summary)
print(summary)

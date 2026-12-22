"""Exploratory comparison of two proposed herbal passages, after release."""
from pathlib import Path
import sys
from itertools import combinations
from collections import defaultdict, Counter

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from corpus import load, ok, herbs, table, slug

rows = load(True)
body = {r.s for r in rows if r.s in herbs and r.k == 'line'}
pair = (4, 74)
pairs = list(combinations(sorted(body), 2))
totals = Counter()
for r in rows:
    if r.k == 'line':
        totals[r.s] += len(r.m)
matched = [p for p in pairs if all(.75*totals[q] <= totals[s] <= 1.25*totals[q]
                                  for s,q in zip(sorted(p,key=totals.get),sorted(pair,key=totals.get)))]
summary, positions, triplets = [], [], []

def check(mode, n):
    pages = defaultdict(set)
    by_scan = defaultdict(lambda:defaultdict(set))
    detail = defaultdict(list)
    for r in rows:
        t = r.base if mode == 'base' else r.strict
        spans = r.groups if mode == 'runs' else ((j,j+n) for j in range(len(t)-n+1))
        for j,k in spans:
            if k-j<n or not ok(r,j,k):
                continue
            key = t[j:k]
            pages[key].add(r.s)
            if r.s in body and r.k == 'line':
                by_scan[r.s][key].add(r.n)
                if r.s in pair:
                    detail[key].append((r,j,k))
    shared = by_scan[4].keys() & by_scan[74].keys()
    for key in sorted(shared):
        for r,j,k in detail[key]:
            positions.append(dict(mode=mode,width=n,df=len(pages[key]),**r.at(j,k)))
    # Lowest ceiling on scan frequency admitting two different matches on
    # strictly increasing rows of both pages, disallowing overlapping evidence.
    def score(p):
        a,b = map(by_scan.get,p)
        if not a or not b:
            return 999
        keys = sorted(a.keys() & b.keys(),key=lambda x:len(pages[x]))
        for i,x in enumerate(keys):
            for m in range(i):
                y = keys[m]
                if ((min(a[x])<max(a[y]) and min(b[x])<max(b[y])) or
                    (min(a[y])<max(a[x]) and min(b[y])<max(b[x]))):
                    return len(pages[x])
        return 999
    cutoff = score(pair)
    for name,pool in [('all',pairs),('length',matched)]:
        results = [score(p) for p in pool if p!=pair]
        summary.append(dict(mode=mode,width=n,controls=name,pairs=len(results),
                            shared=len(shared),target_ceiling=cutoff if cutoff<999 else '-',
                            controls_better=sum(x<cutoff for x in results),
                            controls_equal=sum(x==cutoff for x in results),
                            controls_any=sum(x<999 for x in results)))

for mode in ('strict','base','runs'):
    for width in ([3] if mode=='runs' else [4,5,6,8]):
        check(mode,width)

# Three distinct adjacent modifiers, always on the same side of one whole
# repeated book run. Require separate lines within a local span.
for mode in ('strict','base'):
    events = defaultdict(lambda:defaultdict(list))
    for r in rows:
        if r.k!='line':
            continue
        t = getattr(r,mode)
        runs = list(r.groups)
        for (i,j),(_,k) in zip(runs,runs[1:]):
            if not ok(r,i,k):
                continue
            for side,fixed,mod in [('left',t[j:k],t[i:j]),('right',t[i:j],t[j:k])]:
                if len(fixed)>=3 and len(mod)>=2 and fixed!=mod:
                    events[r.s][side,fixed].append((r.n,mod,i,k))
    for width in [3,5,10000]:
        scans = set()
        for s,groups in events.items():
            for (side,fixed),ev in groups.items():
                if len({x[1] for x in ev})<3:
                    continue
                found = False
                for a,b,c in combinations(sorted(ev),3):
                    if c[0]-a[0]>=width or not a[0]<b[0]<c[0] or len({a[1],b[1],c[1]})<3:
                        continue
                    scans.add(s)
                    if s==74:
                        triplets.append(dict(mode=mode,span=width,side=side,fixed=slug(fixed),
                            lines=','.join(str(x[0]) for x in (a,b,c)),
                            modifiers=' / '.join(slug(x[1]) for x in (a,b,c))))
                    found=True
                    break
                if found and s!=74:
                    break
        print(mode,width,len(scans),'of',len(events),'herbal',len(body&scans),'target',74 in scans)
table(HERE/'triples.tsv',triplets)
table(HERE/'summary.tsv',summary)
table(HERE/'shared.tsv',positions)
print('target lengths',totals[4],totals[74])

# Compare openings and test whether the same two outer runs could recur in
# another series with a different middle member. A necessary condition is
# that each outer run occurs as a whole elsewhere.
openings = defaultdict(set)
full = defaultdict(set)
whole = defaultdict(list)
for r in rows:
    for j,k in r.groups:
        if ok(r,j,k):
            whole[slug(r.strict[j:k])].append((r.s,r.n))
    for j in range(len(r.m)-4):
        if ok(r,j,j+5):
            key = slug(r.strict[j:j+5])
            full[key].add(r.s)
            if r.k=='line' and r.n<=4:
                openings[key].add(r.s)
print('opening',[(k,len(full[k])) for k in openings if set(pair)<=openings[k]])
for t in triplets:
    if t['mode']=='strict' and t['span']==3:
        for key in t['modifiers'].split(' / '):
            print(key,'all',len(whole[key]),'on 74',[n for s,n in whole[key] if s==74])

"""Recount secondary tests directly from the reading book, without fitting to reserve."""
from bisect import bisect_left
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import groupby, pairwise
from math import log2
from pathlib import Path
from statistics import mean
import json

book = Path(__file__).resolve().parents[2] / "readings.js"
raw = book.read_bytes()
pages = json.loads(raw.decode().split("=", 1)[1].strip().rstrip(";"))["pages"]
hold = {37,38,39,40,73,74,75,76,101,102,103,104,119,120,131,132,
        145,146,147,148,167,168,175,176,191,192,199,200}
drop = {128,129,130,132,156,164,165,171,179,181}
print("book", sha256(raw).hexdigest())


def band(s):
    return bisect_left([42,82,120,158,182,206],s)


def usable(m):
    return not m[4] and m[1] != "?"


def expanded(fragment, variants=False):
    return tuple((m[2] if variants and m[2] else m[1]) if usable(m) else None
                 for m in fragment)


def distance(a,b):
    return b[5][0] - a[5][2]


def grouped(marks):
    sites = {}
    for m in marks:
        sites.setdefault(m[0], []).append(m)
    assert [m for site in sites.values() for m in site] == marks
    return list(sites.values())


def fragments(p):
    for n,k,rs in p["lines"]:
        if k=="line":
            for _,runs in groupby(rs,lambda r:r[1]):
                yield n,[m for r in runs for m in r[5]]


def match(records):
    # Difference in G1 rates for G75 versus alternatives, conditioning on exact stratum.
    by = defaultdict(lambda: ([],[]))
    for key,prev,present in records:
        by[key][prev=="G75"].append(present)
    num,den = Counter(), Counter()
    sites = 0
    for (s,*_), (a,b) in by.items():
        if a and b:
            w = len(a)*len(b)/(len(a)+len(b))
            sites += len(a)+len(b)
            num[s] += w*(mean(b)-mean(a))
            den[s] += w
    return sites, round(num.total()/den.total(),5), sum(x>1e-8 for x in num.values()), len(num)


def attachment():
    observed,editorial = Counter(),Counter()
    left, right = [],[]
    queries,universal = [], []
    gaps75 = []
    for p in pages:
        s = p["scan"]
        if s not in hold:
            continue
        flags = {r[5][0][0]:r[2].rstrip("^") for _,_,rs in p["lines"] for r in rs}
        for n,m in fragments(p):
            x = expanded(m)
            exact = expanded(m,True)
            for i,prev in enumerate(x[:-1]):
                if prev=="G75" and x[i+1] and i and x[i-1] and len({t[0] for t in m[i-1:i+2]})==3:
                    gaps75.append((distance(m[i-1],m[i])>=20,distance(m[i],m[i+1])>=20))
                if prev not in ("G75","G54","G63","G9"):
                    continue
                yes = x[i+1]=="G1"
                j = i+1+yes
                if j>=len(x) or not x[j] or len({t[0] for t in m[i:j+1]}) != j-i+1:
                    continue
                observed[yes,x[j]=="G87"] += 1
                if yes and x[j]=="G87":
                    left.append(distance(m[i],m[i+1]))
                    right.append(distance(m[i+1],m[j]))
                    editorial[flags.get(m[i+1][0]),flags.get(m[j][0])] += 1
                if x[j:j+2]!=("G87","G3") or j+5>len(m) or None in x[j:j+5]:
                    continue
                key = (s,exact[j:j+5])
                queries.append((key,prev,yes))
                # Control lateral position and require the same wide gap before either choice.
                if distance(m[i],m[i+1])>=20:
                    universal.append(((*key,4*m[i][5][2]//p["width"]),prev,yes))
    print("G1 by G87",observed,editorial)
    print("G1 before/after >=20",sum(v>=20 for v in left),sum(v>=20 for v in right),len(left))
    print("G1 exact",Counter((k=="G75",y) for _,k,y in queries),match(queries))
    print("G1 exact, wide, page x quarter",match(universal))
    print("G75 before/after >=20 all interior triples",Counter(gaps75))


def transfer():
    # Test the consequence of excluding overlapping training scans from morph.
    observations = []
    for p in pages:
        s = p["scan"]
        for n,m in fragments(p):
            x = expanded(m)
            for i,left in enumerate(x[:-1]):
                if left not in ("G75","G54","G63","G9"):
                    continue
                present = int(x[i+1]=="G1")
                j = i+1+present
                if j+5>len(m) or x[j:j+2]!=("G87","G3") or None in x[j+2:j+5]:
                    continue
                if len({v[0] for v in m[i:j+1]})==j-i+1:
                    observations.append((s,present,(band(s),left,x[j+2:j+5])))
    for omit in (set(),drop):
        counts = defaultdict(Counter)
        for s,present,key in observations:
            if s not in omit and s not in hold:
                for i in range(4):
                    counts[key[:i]][present] += 1
        loss = [[],[],[]]
        for s,present,key in observations:
            if s in hold:
                predicted = (counts[()][present]+1)/(counts[()].total()+2)
                for i,row in enumerate(loss,1):
                    sample = counts[key[:i]]
                    predicted = (sample[present]+20*predicted)/(sample.total()+20)
                    row.append(-log2(predicted))
        print("G1 loss strict",bool(omit),"N train",counts[()].total(),[round(mean(row),5) for row in loss])


def frames():
    cups,outer = [],[]
    opening = []
    for p in pages:
        s = p["scan"]
        if s not in hold or s in drop:
            continue
        for n,m in fragments(p):
            a = grouped(m)
            z = [expanded(t) for t in a]
            y = [t if None not in t else None for t in z]
            gaps = [None]+[distance(l[-1],r[0]) for l,r in pairwise(a)]
            for i in range(1,len(a)-3):
                if y[i] in (("G75",),("G54",),("G63",),("G57","G8","G9"),("G57","G8","G8","G9")):
                    has = y[i+1]==("G1",)
                    j = i+1+has
                    if y[j:j+2]!=[("G87",),("G3",)] or j+4>len(a) or None in y[i-1:j+4]:
                        continue
                    opening.append(((s,*y[j+2:j+4]),y[i][0],has,gaps[i+1],max(gaps[i+2:j+3])))
                elif y[i] in (("G2",),("G3",),("G5",)) and y[i+1]==("G296",):
                    double = y[i+2]==("G296",)
                    j = i+2+double
                    end = j+(y[j]==("G64",))
                    if j+1>=len(y) or y[end]!=("G75",) or None in y[i-1:j+2]:
                        continue
                    cups.append((y[i][0]=="G3",double,max(gaps[i+1:end+1])>=20))
                    if end+1<len(y) and y[end+1]:
                        outer.append(gaps[end+1])
    print("openings",Counter((k=="G75",v) for _,k,v,_,_ in opening),
          "wide exact right2",match((q,k,v) for q,k,v,d,_ in opening if d>=20),
          "inside wide",sum(h>=20 for *_,h in opening))
    print("cups G3/double/inside wide",Counter(cups),"after wide",sum(h>=20 for h in outer),len(outer))


def entries():
    for p in pages:
        s = p["scan"]
        if s in drop or not p["lines"]:
            continue
        j,last,entry = 0,0,[]
        for n,k,rs in p["lines"]:
            flags = p["divisions"][j:j+len(rs)]
            j += len(rs)
            if k!="line" or n!=last+1 or n in p["layout"]["open"] or "inside" in flags:
                entry = None
            last = n
            if k!="line":
                continue
            if entry is not None:
                entry.append((n, grouped([m for r in rs for m in r[5]])))
            if flags[-1] in ("star","upper","lower","layout","reviewed"):
                if entry:
                    yield s,entry
                entry = []


def feature(sites,mode):
    out = Counter()
    pool = {"G7":"G3","G6":"G4","G5":"G2"} if mode=="pooled" else {}
    for site in sites[4:16]:
        if all(map(usable,site)):
            out[tuple(pool.get(x,x) for x in expanded(site,mode=="variant"))] += 1
    return out


def minus(a,b):
    d=a.copy()
    d.subtract(b)
    return d


def order(es,mode):
    def pairs(shift):
        for s,e in es:
            if len(e)>=3+shift and min(len(r[1]) for r in e[:2+shift])>=20:
                a,b = [feature(r[1],mode) for r in e[shift:shift+2]]
                yield s,a,b
    dev = [(s,minus(a,b)) for s,a,b in pairs(0) if s not in hold]
    scores = defaultdict(list)
    totals = [Counter(),Counter()]
    for k in (None,*range(6)):
        numerator,denominator = Counter(),Counter()
        for s,d in dev:
            if k is None or band(s)!=k:
                numerator.update(d)
                denominator.update({t:x*x for t,x in d.items()})
        for shift in range(1+(k is None)):
            for s,a,b in pairs(shift):
                if (s in hold)!=(k is None) or (k is not None and k!=band(s)):
                    continue
                score = sum(d*numerator[t]/(16+denominator[t]) for t,d in minus(a,b).items())
                result = int(score>1e-8)-int(score<-1e-8)
                if k is not None:
                    scores["dev bands"].append(result)
                elif shift:
                    scores["shift"].append(result)
                else:
                    scores["reserve"].append(result)
                    for h,t in zip(totals,(a,b)):
                        h.update(t)
                    if mode=="base" and all(h[(g,)]==0 for h in [a,b] for g in ["G6","G7"]):
                        scores["no G6,G7"].append(result)
                        if a["G5",]==b["G5",]:
                            scores["also equal G5"].append(result)
    print("order",mode, {k:(v.count(1),v.count(0),len(v)) for k,v in scores.items()})
    if mode=="base":
        print("totals first/second",[(t,a[(t,)],b[(t,)]) for a,b in [totals] for t in ["G7","G6","G3","G4","G5","G2"]])


def pairing(es):
    weights = Counter()
    scores = []
    for (s,e),(t,f) in pairwise(es):
        if s!=t or e[-1][0]+1!=f[0][0] or min(len(e),len(f))<2:
            continue
        four = [r[1] for r in (e[0],f[0],e[-1],f[-1])]
        if min(map(len,four))<20:
            continue
        a,b,c,d = [feature(q,"base") for q in four]
        product = {(i,j):x*y for i,x in minus(a,b).items() for j,y in minus(c,d).items()}
        if s in hold:
            scores.append(product)
        else:
            weights.update(product)
    results = [sum(x*weights[t] for t,x in q.items()) for q in scores]
    print("pairing wins/ties/total",sum(x>0 for x in results),results.count(0),len(results))


if __name__=="__main__":
    attachment()
    transfer()
    frames()
    es = list(entries())
    print("entries",Counter(s in hold for s,e in es))
    for mode in ("base","pooled","variant"):
        order(es,mode)
    pairing(es)

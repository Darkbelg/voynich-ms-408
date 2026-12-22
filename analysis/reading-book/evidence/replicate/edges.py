"""Recount detached strings and shifted-cut tests with and without view exclusions."""
from collections import Counter, defaultdict
from itertools import groupby, pairwise
from math import log2
from statistics import mean
from check import pages, hold, drop, expanded, grouped, fragments, usable, distance


def sources(omit):
    for p in pages:
        s = p["scan"]
        if s in hold or s in omit:
            continue
        for n,k,rs in p["lines"]:
            if k=="label":
                m = [x for r in rs for x in r[5]]
                if all(map(usable,m)):
                    yield s,m


def role(sites):
    return [(t[0][1],t[-1][1]) if all(map(usable,t)) else None for t in sites]


def crossings():
    for p in pages:
        if p["scan"] not in hold:
            continue
        previous = None
        flags = iter(p["divisions"])
        for n,k,rs in p["lines"]:
            div = [next(flags) for r in rs]
            if k!="line" or "inside" in div:
                previous = None
                continue
            for j,(_,chunk) in enumerate(groupby(rs,lambda r:r[1])):
                a = role(grouped([x for r in chunk for x in r[5]]))
                if previous and len(a)>=2 and len(previous)>=2:
                    if j or last+1==n:
                        four = previous[-2:]+a[:2]
                        if all(four):
                            yield "join" if j else prev_kind,four
                previous = a
            if n in p["layout"]["open"]:
                previous = None
            last,prev_kind = n,"entry" if div[-1] else "wrap"


def wrap(omit):
    counts = defaultdict(Counter)
    for s,m in sources(omit):
        sites = role(grouped(m))
        if len(sites)>=3:
            for j,(a,b) in enumerate(sites):
                counts["opening",j==0][a]+=1
                counts["closing",j+1==len(sites)][b]+=1
    def weight(sign,name):
        a,b = counts[name,True],counts[name,False]
        d = (a[sign]+b[sign])*20/(a.total()+b.total())
        return log2((a[sign]+d)*(b.total()+20)/((b[sign]+d)*(a.total()+20))) if d else 0
    wins = defaultdict(list)
    for kind,four in crossings():
        left,cut,right = [weight(a[1],"closing")+weight(b[0],"opening") for a,b in pairwise(four)]
        wins[kind].append(mean(int(cut>v)+0.5*int(cut==v) for v in (left,right)))
    print("training labels",counts["opening",True].total(),"N/wins",{
          k:(len(v),round(mean(v),5)) for k,v in wins.items()})


def windows(m,sizes):
    # Work in whole physical locations, then match the expanded base signs.
    sites = grouped(m)
    for start in range(1,len(sites)-2):
        if not usable(sites[start-1][-1]):
            continue
        seq,ds = (),[]
        for end in range(start,len(sites)-1):
            seq += expanded(sites[end])
            if None in seq or len(seq)>max(sizes):
                break
            ds.append(distance(sites[end-1][-1],sites[end][0]))
            if len(seq) in sizes and end>start and usable(sites[end+1][0]):
                after = distance(sites[end][-1],sites[end+1][0])
                if max(after,*ds)<=150:
                    yield seq,len(ds),min(ds[0],after)>max(0,*ds[1:])


def labels(omit):
    forms = {expanded(m) for s,m in sources(omit) if 121<=s<=182 and len(m)>=3 and m[0][0]!=m[-1][0]}
    sizes = {len(a) for a in forms}|set(range(3,9))
    freq = Counter()
    for p in pages:
        s = p["scan"]
        if s in hold or 121<=s<=182:
            continue
        for n,m in fragments(p):
            x = expanded(m)
            for i in range(len(x)):
                if i and m[i-1][0]==m[i][0]:
                    continue
                for j in range(i+3,min(len(x),i+8)+1):
                    if (j==len(m) or m[j-1][0]!=m[j][0]) and None not in x[i:j]:
                        freq[x[i:j]]+=1
    hits = Counter()
    successes = 0
    pairs = [[],[]]
    same_queries = []
    for p in pages:
        if p["scan"] not in hold:
            continue
        strata = defaultdict(lambda:([],[]))
        for n,m in fragments(p):
            for x,length,ok in windows(m,sizes):
                if x in forms:
                    hits[x]+=1
                    successes+=ok
                if len(x)<=8:
                    key = len(x),length,freq[x].bit_length()
                    for c in (key,key+(x[0],x[-1])):
                        strata[c][x in forms].append(ok)
        for k,(control,test) in strata.items():
            if test and control:
                pairs[len(k)>3].extend((y,mean(control)) for y in test)
                if len(k)>3:
                    # On the endpoint-eligible set, recover the original broad comparison.
                    same_queries.extend([mean(strata[k[:3]][0])]*len(test))
    print("labels, recovered, hits, enclosed",len(forms),len(hits),hits.total(),successes)
    print("broad control rate on endpoint-eligible queries",round(mean(same_queries),5))
    for group in pairs:
        print("matched N, wins, rates",len(group),sum(x for x,y in group),
              round(mean(x for x,y in group),5),round(mean(y for x,y in group),5))


if __name__=="__main__":
    for omit in (set(),drop):
        print("strict",bool(omit))
        wrap(omit)
        labels(omit)

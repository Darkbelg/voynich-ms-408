"""Reproduce the counts from reader.txt alone, using Python's standard library."""
from collections import Counter, defaultdict
from pathlib import Path
import re

def load():
    with Path(__file__).with_name("reader.txt").open(encoding="utf-8") as source:
        for line in source:
            addr, symbols = line.rstrip("\n").split("\t")
            yield addr, symbols.replace("^", "")


def windows(b):
    for i, shape in enumerate(b):
        if 0 < i < len(b)-1 and set(b[i-1:i+2]).isdisjoint(" ·?"):
            yield b[i-1]+b[i+1], shape


def signs(by_doc):
    return Counter("higher" if x>y else "tie" if x==y else "lower" for x,y in by_doc.values())


def openings(rows):
    # Test with documents containing an indexed .001 as well as a later row.
    docs = {a[:3] for a,b in rows if a.endswith(".001")} & {a[:3] for a,b in rows if not a.endswith(".001")}
    print("documents with .001 and a later segment",len(docs))
    stats = defaultdict(Counter)
    paired = defaultdict(Counter)
    focus = defaultdict(Counter)
    for addr,b in rows:
        doc,seg = addr.split(".")
        if doc not in docs:
            continue
        opening = seg=="001"
        for key in ["all",b[0]]:
            c = stats[opening,key]
            c["rows"] += 1
            c["lead"] += b[0] in "■△"
            c["noninitial △"] += '△' in b[1:]
            c["both"] += b[0] in "■△" and '△' in b[1:]
            for frame,r in windows(b):
                if r in "△■":
                    c[r] += 1
                    if frame=="▲◆":
                        c["▲"+r+"◆"] += 1
        for frame,r in windows(b):
            if r in "△■":
                paired[doc,frame][opening,r]+=1
            if frame=="▲◆":
                focus["first" if opening else ("later lead" if b[0] in "■△" else "later other")][r]+=1
    print("▲_◆",dict(focus))
    for which in [True,False]:
        for first in ["all","■","△"]:
            print("opening",which,"starts",first,stats[which,first])
    # Sum separately by document. Each pair uses a matched left and right shape.
    vote = defaultdict(lambda:[0,0])
    for (doc,frame),c in paired.items():
        if sum(c[True,r] for r in "■△") and sum(c[False,r] for r in "■△"):
            vote[doc][0]+=c[True,"△"]*c[False,"■"]
            vote[doc][1]+=c[True,"■"]*c[False,"△"]
    print("matched: opening △ vs later ■, reverse, by-doc sign",
          sum(x for x,y in vote.values()),sum(y for x,y in vote.values()),signs(vote))
    print("reverse docs", [d for d,(x,y) in vote.items() if y>x])


def middle(rows):
    wall = defaultdict(Counter)
    votes=defaultdict(Counter)
    for addr,b in rows:
        for frame,r in windows(b):
            wall[frame][r]+=1
            if r in "▲✦":
                votes[addr[:3],frame][r]+=1
                votes[addr,frame][r]+=1
    for right in "□◈▼":
        for left in "◆★◉■":
            print(left+"_"+right,wall[left+right],wall[left+right].total())
        for grouping in (3,7):
            paired = {}
            for doc in {addr[:grouping] for addr,b in rows}:
                x,y = votes[doc,"◆"+right],votes[doc,"★"+right]
                if x and y:
                    paired[doc] = (x["▲"]*y["✦"],x["✦"]*y["▲"])
            print(grouping,"◆_ vs ★_ for",right,signs(paired))


    four=[l+r for l in "◆★" for r in "□◈"]
    six=four+["◆▼","★▼"]
    for frames in [four,six]:
        print("frames",frames,"total",sum(wall[x].total() for x in frames),
              "rule",sum(wall[x]["▲" if x in ("◆□","◆◈") else "✦"] for x in frames),
              "left",sum(wall[x]["▲" if x[0]=="◆" else "✦"] for x in frames),
              "best right alone",sum(max(sum((wall[x] for x in frames if x[1]==r),Counter()).values()) for r in {x[1] for x in frames}))


def echo(rows):
    for lag in (1,2):
        pairs = Counter()
        for a,b in rows:
            x=re.split("[ ·]",b)
            for u,v in zip(x,x[lag:]):
                if min(len(u),len(v))>=3 and '?' not in u+v and u[0]!=v[0]:
                    pairs[u[-2:]==v[-2:]]+=1
        print("echo",lag,pairs[True],pairs.total())


if __name__ == "__main__":
    data=list(load())
    # Last document excluded from test because its final rows were previewed.
    for low,high in [(3,94),(95,204)]:
        print(low,high)
        part=[(a,b) for a,b in data if low<=int(a[:3])<=high]
        print(len(part),"rows")
        openings(part)
        middle(part)
        echo(part)

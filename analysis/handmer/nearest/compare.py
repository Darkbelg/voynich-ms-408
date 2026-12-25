"""Recheck the nearest-text claim with the live visual inventory, offline."""
import csv
import hashlib
import io
import json
import math
from pathlib import Path
import statistics
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE.parents[1] / "translation"))
import audit
import book
import corpus

N = audit.N
CAT = {r["id"]:r for r in audit.rows("catalog.jsonl")}
F = {(r["id"], r["N"]): r["W"] | r["C"] for r in audit.rows("features.jsonl")
     if r.get("C") and "error" not in r}
POOL = [k for k,d in CAT.items() if d["tier"] == "full" and d["iso3"]
        and not d["constructed"] and (k, N) in F]
PERIOD = {k for k in POOL if CAT[k]["source"] == "extra_c1400"
          and CAT[k]["genre"] in {"medical", "herbal", "astrology", "astro"}}
assert len(POOL) == 1447 and len(PERIOD) == 8
BANG = "ebible:bsj"
KON = "extra:c1400_gmh_megenberg_buch_natur_pfeiffer"
OUTPUT = []
VALUES = []
PERIOD_ROWS = []
HISTORICAL = []


def emit(name, records):
    out = io.StringIO()
    w = csv.DictWriter(out, list(records[0]), delimiter="\t", lineterminator="\n")
    w.writeheader()
    w.writerows(records)
    dest = HERE / (name + ".tsv")
    if "--write" in sys.argv:
        dest.write_text(out.getvalue())
    assert dest.read_text() == out.getvalue(), dest


def distances(n):
    columns = list(F["VMS:zl", n])
    def scale(key):
        a = [F[k, n][key] for k in POOL]
        m = statistics.median(a)
        return 1.4826 * statistics.median(abs(x-m) for x in a) or 1
    scales = {k:scale(k) for k in columns}
    # Translation by the common median cancels in every distance.
    def point(row):
        return tuple(row[k]/scales[k] for k in columns)
    points = {k:point(F[k, n]) for k in POOL}
    closest = [min(math.dist(p,q) for j,q in points.items() if j!=k)
               for k,p in points.items()]
    def score(sample, encoding, row, start="", end=""):
        x = point(row)
        rank = sorted((math.dist(x,p),k) for k,p in points.items())
        order = {k:i for i,(_,k) in enumerate(rank,1)}
        d, winner = rank[0]
        if sample=="ZL" and n==N:
            earlier = json.loads((HERE.parent/"audit.json").read_text())["comparison"]
            assert math.isclose(d,earlier["distance"]) and winner==BANG
            assert order[KON]==176 and sum(t<d for t in closest)==1443
        desc = dict(sample=sample, signs=encoding, n=n, start_word=start, end_word=end)
        VALUES.append(desc | row)
        history = [(t,k) for t,k in rank if CAT[k]["period"]=="historical"]
        for t,k in history[:5]:
            HISTORICAL.append(desc | dict(historical_count=len(history), text=k,
                name=CAT[k]["name"], genre=CAT[k]["genre"], rank=order[k], distance=round(t,4)))
        for t,k in rank:
            if k in PERIOD:
                PERIOD_ROWS.append(desc | dict(text=k, rank=order[k], distance=round(t,4)))
        best_period = min(PERIOD, key=order.get)
        OUTPUT.append(desc | dict(nearest=CAT[winner]["name"], id=winner, distance=round(d,4),
            runner_up=CAT[rank[1][1]]["name"], second_distance=round(rank[1][0],4),
            closer_in_pool=sum(t<d for t in closest), Bangwinji_rank=order[BANG],
            Konrad_rank=order[KON], period_first=best_period, period_rank=order[best_period]))
    return score


def encode(ids, runs, expanded, variants):
    # Private integer labels are only used to measure equality. No transliteration.
    labels = {}
    def parts(m):
        code = m["code"]
        if code!="G13":
            return [m["variant"] or code] if variants else [code]
        tip = (m.get("returnVariant") or "G9") if variants else "G9"
        if expanded:
            return ["G57"] + ["G8"] * m["slants"] + [tip]
        return [(code, m["slants"], m.get("returnVariant") if variants else None)]
    return ["".join(chr(0xe000 + labels.setdefault(c,len(labels)))
                    for m in runs[w] for c in parts(m)) for w in ids]


def main():
    for row in book.table(HERE/"sources.tsv"):
        p = HERE/row["path"]
        assert hashlib.sha256(p.read_bytes()).hexdigest()==row["sha256"], p
    words, runs, segments = book.collect()
    # Check that the repeat count is not chiefly a consequence of dropping open runs.
    neighbours = {(a["word"],b["word"]) for ms in segments.values()
                  for a,b in zip(ms,ms[1:]) if a["word"] != b["word"]}
    repeats = []
    ids = list(runs)
    assert len(ids)==37258
    horizontal = [w for w in ids if all(m["line"] is not None for m in runs[w])]
    assert len(horizontal)==33429
    # Match the previously published predictability for each coding on the same ink.
    for r in book.table(HERE.parent/"sensitivity.tsv"):
        if r["sample"]!="horizontal" or r["gap_rule"]!="indexed" or r["G13"]=="pooled":
            continue
        s = " ".join(encode(horizontal,runs,r["G13"]=="expanded",int(r["variants"])))
        assert round(audit.entropy(zip(s,s[1:]))-audit.entropy(s),6)==float(r["h2"])
    prose = []
    for lines in corpus.pages().values():
        for line in lines:
            if line and line[0].kind=="line":
                for u in corpus.units([line]):
                    w=u[0].word
                    if w in runs:
                        assert [m.ink for m in u]==[m["id"] for m in runs[w]]
                        prose.append(w)
    assert len(prose)==len(set(prose))
    print("Ordinary lines",len(prose),"remaining",len(prose)%5000)
    for n in (N,5000):
        score = distances(n)
        score("ZL", "edition", F["VMS:zl",n])
        if n==N:
            score("Handmer OCR","edition",F["VMS:ocr",n])
            samples = [("first",ids[:n]),("last",ids[-n:])]
        else:
            samples = [(f"lines_{i//n+1}",prose[i:i+n]) for i in range(0,len(prose)-n+1,n)]
        for label, subset in samples:
            for variants in ([True,False] if n==N else [True]):
                for expanded in [False,True]:
                    mode = ("expanded" if expanded else "whole") + ("_tags" if variants else "_pooled")
                    stream = encode(subset,runs,expanded,variants)
                    assert len(stream)==n and len(set(stream))>=1000
                    if label=="first" and variants and not expanded:
                        for i,(a,b) in enumerate(zip(subset,subset[1:])):
                            if stream[i]==stream[i+1]:
                                repeats.append(dict(left=a,right=b,scan=words[a]["scan"],
                                    folio=words[a]["folio"],direct_in_segment=int((a,b) in neighbours),
                                    gap=words[a]["after"],left_ink=words[a]["ink"],
                                    right_ink=words[b]["ink"],left_box=words[a]["box"],
                                    right_box=words[b]["box"]))
                    score(label,mode,audit.language_features(stream),subset[0],subset[-1])
    emit("nearest",OUTPUT)
    emit("features",VALUES)
    emit("period",PERIOD_ROWS)
    emit("historical",HISTORICAL)
    emit("repeats",repeats)
    print("Checked",len(OUTPUT),"rankings")


if __name__=="__main__":
    main()

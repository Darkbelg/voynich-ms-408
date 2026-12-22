"""One release check for the post-score additions and unchanged development evidence."""
import csv
import gzip
import hashlib
from collections import Counter
from gate import verify
from catalogue import HERE, ORIENT, rows, table
from visibility import OUT, MAP

def check():
    frozen=HERE/"development.sha256"
    assert hashlib.sha256(frozen.read_bytes()).hexdigest()=="0445ee5e0234d0a4ac5ec3b0c0de1bae4626209c4adc28d49697e7d1d8ac772c"
    for line in frozen.read_text().splitlines():
        digest,name=line.split("  ",1)
        assert hashlib.sha256((HERE/name).read_bytes()).hexdigest()==digest,name
    verify("extension")
    old=HERE/"development"
    assert not {s["scan"] for s in rows(old/"sources.jsonl")} & {s["scan"] for s in rows(OUT/"sources.jsonl")}
    all_regions={r["id"]:r for r in table(MAP/"regions.csv")}
    traces=Counter()
    sites=set()
    area=Counter()
    parents=set()
    for folder in (old,OUT):
        for s in rows(folder/"sites.jsonl"):
            assert s["id"] not in sites
            sites.add(s["id"])
            if s["parent_id"] in all_regions:parents.add(s["parent_id"])
            if folder==OUT:
                img=f'details{s["sheet"]}.png' if s["id"].startswith("d") else f'fields/{s["sheet"]:02}.png'
                assert (OUT/img).is_file()
        for row in rows(folder/"areas.jsonl"):area.update(row["area_px"])
        for row in rows(folder/"regions.jsonl"):
            assert row["parent_id"] not in traces
            traces[row["parent_id"]]=sum(v for k,v in row["counts"].items() if k not in ("no_middle","padding"))
    assert set(traces)==set(all_regions) and all(traces.values())
    context=rows(OUT/"context.jsonl")
    obs={r["parent_id"] for r in context if r["state"]=="obscured"}
    assert obs=={k for k,r in all_regions.items() if r["state"]=="obscured"} and len(obs)==7
    assert {r["parent_id"]for r in context if r["projection"]}=={"s133-004","s134-001"}
    for record in context:
        assert (OUT/record["context"]).is_file() and (HERE/record["primary_view"]).is_file()
        if record["projection"]: assert (ORIENT/record["projection"]["view"]).is_file()
    for who in ("C","D"):
        with (OUT/f"edges{who}.tsv").open() as f:
            records=list(csv.reader(f,delimiter="\t"))
        assert len(records)==9 and all(len(r)==3 for r in records)
        assert {r[0]for r in records}=={r["parent_id"]for r in context}
    visibility=rows(OUT/"visibility.jsonl")
    assert len(visibility)==329 and sum(bool(r["ring"])for r in visibility)==6
    assert sum(r["state"]=="unresolved" for r in visibility)==89
    assert Counter(r["repeat_of"]for r in visibility if r["repeat_of"])==Counter({"s157-005":3,"s168-006":1,"s170-008":1})
    marks=rows(OUT/"trace-warnings.jsonl")
    assert {r["obscured"]for r in marks}==obs
    flags={m["id"]for m in marks}
    views={r["parent_id"]:r for r in rows(OUT/"regions.jsonl")}
    with gzip.open(OUT/"traces.tsv.gz","rt") as f:
        for t in csv.DictReader(f,delimiter="\t"):
            key=t["parent_id"]
            if key in obs:assert t["id"] in flags
            flags.discard(t["id"])
            if all_regions[key]["kind"]=="ring":
                v=views[key]
                ring=next(r["ring"] for r in visibility if r["parent_id"]==key)
                assert v["trim"]<=int(t["u0"])-v["offset"]<int(t["u1"])-v["offset"]<=int(ring["width"])-v["trim"]
    assert not flags
    assert len(rows(OUT/"exposures.jsonl"))==7
    assert {s["id"]for s in rows(OUT/"details.jsonl")}=={m["site_id"]for m in rows(OUT/"measurements.jsonl")}
    print("Combined verified",len(sites),"sites",len(parents),"paired region parents",len(traces),"regions",sum(traces.values()),"windows",dict(area))
    print("Development unchanged",len(frozen.read_text().splitlines()),"files")

if __name__=="__main__":check()

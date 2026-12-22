"""Release gate for the actual locations, coverage, coordinate transforms and evidence."""
from catalogue import *
from passages import inputs,to_source
from traces import FIELDS
from find import search
from collections import Counter
import gzip
import sys

def verify(phase):
    scans,regions,layout,rings,repeats=inputs(phase)
    out=HERE/phase
    sources=rows(out/"sources.jsonl")
    assert {s["scan"] for s in sources}==scans.keys()
    for n,s in scans.items():
        with np.load(out/f"grid/{n:03}.npz",allow_pickle=False) as g:
            assert str(g["yale_id"])==s["yale_id"] and g["size"].tolist()==frame(s)[2:]
            assert g["counts"].shape==((s["height"]+31)//32,(s["width"]+31)//32,7)
    areas=rows(out/"areas.jsonl")
    assert len(areas)==len(scans) and all(a["processed"] for a in areas)
    sites=rows(out/"sites.jsonl")
    notes=rows(out/"observations.jsonl")
    assert {s["scan"] for s in sites}==scans.keys()
    for p in table(COORD/("development.csv" if phase=="development" else "reserve.csv")):
        assert any(s["scan"]==int(p["scan"]) and s["panel"]==p["panel"] and
                   int(p["left"])<=s["center"][0]<int(p["right"]) and
                   int(p["top"])<=s["center"][1]<int(p["bottom"]) for s in sites),p
    assert len(set(s["id"] for s in sites))==len(sites)
    assert len(notes)==2*len(sites) and all(len(p["readers"])==2 for p in rows(out/"comparisons.jsonl"))
    for s in sites:
        n=s["scan"]
        assert s["source"]==scans[n]["source"] and (ROOT/s["source"]).is_file()
        assert (HERE/s["orientation_ref"].split("#")[0]).is_file()
        assert inside(s["box"],s["context_box"]) and inside(s["context_box"],frame(scans[n]))
        if s.get("anchor"):
            r=regions[s["parent_id"]]
            u,v=s["anchor"]
            u+=int(rings.get(r["id"],{}).get("u_offset",0))
            assert [round(a) for a in to_source(r,u+.5,v+.5)]==s["center"]
    if phase=="development":
        assert len(rows(out/"duplicate-notes.jsonl"))==2
        assert len(list(search(out,scan=5,phrase="short raised arch")))==6
        assert len(rows(out/"measurements.jsonl"))==18
        for s in rows(out/"fields.jsonl"):
            assert (out/f'fields/{s["sheet"]:02}.png').is_file()
        assert all(r["site_id"] in {s["id"]for s in sites}for r in rows(out/"diagnostics.jsonl"))
    ids=set()
    counts=Counter()
    with gzip.open(out/"traces.tsv.gz","rt") as f:
        for t in csv.DictReader(f,delimiter="\t"):
            key=t["parent_id"]
            counts[key]+=1
            r=regions[key]
            scan=scans[int(t["scan"])]
            assert t["id"] not in ids and t["yale_id"]==scan["yale_id"]==r["image_id"]
            ids.add(t["id"])
            box=[int(t[k])for k in ("x0","y0","x1","y1")]
            assert inside(box,frame(scan)),t
            assert int(t["weak"])>=int(t["middle"])>=int(t["strong"])
            assert (key in repeats)==(t["status"]=="linked")
            if counts[key]==1 or counts[key]%31==0:
                u,v,w,h=[int(t[k])for k in ("u0","v0","u1","v1")]
                x,y=to_source(r,(u+w)/2,(v+h)/2)
                if 0<=x<scan["width"] and 0<=y<scan["height"] and (r["kind"]=="ring" or
                    int(r["x0"])<=x<int(r["x1"]) and int(r["y0"])<=y<int(r["y1"])):
                    assert box[0]<=x<box[2] and box[1]<=y<box[3],t
    assert counts.keys()==regions.keys()
    for entry in rows(out/"regions.jsonl"):
        assert (HERE/entry["view"]).is_file()
        assert counts[entry["parent_id"]]==sum(v for k,v in entry["counts"].items() if k not in ("padding","no_middle"))
    print(f"PASS {len(scans)} scans, {len(sites)} paired fields and details, {len(counts)} regions, {len(ids)} addressable trace windows")

if __name__=="__main__":verify(sys.argv[1])

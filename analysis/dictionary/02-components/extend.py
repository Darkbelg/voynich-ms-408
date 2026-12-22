"""Supply the two post-score reader sets to the frozen measurement and comparison functions."""
import json
from collections import Counter
import numpy as np
from PIL import Image
from assemble import parse, interior
from catalogue import HERE, ROOT, rows, write, release, annotate, report
from measure import connected
from visibility import join

out=HERE/"extension"

def diagnostics(scans):
    # Both close readers left this taper unsettled. Same inclusive ceiling as probes.py.
    x,y,r,b=box=[860,470,889,512]
    with Image.open(ROOT/scans[25]["source"]) as im:
        d=np.asarray(im.crop(box).convert("L"))
    anchors=[[881,482],[873,507]]
    a,b0=[(u-x,v-y) for u,v in anchors]
    ceilings=[]
    for diag in (False,True):
        lo,hi=0,255
        while lo<hi:
            t=(lo+hi)//2
            if connected(d<=t,a,b0,diag):hi=t
            else:lo=t+1
        ceilings.append(lo)
    write(out/"diagnostics.jsonl",[dict(site_id="d025-867-513",box=box,anchors=anchors,
          min_L4_8=ceilings,levels=np.percentile(d,[25,50,75]).tolist())])

def build():
    scans,regions=release("extension")
    sites={}
    notes=[]
    for series,folder in [("fields","readers"),("details","close")]:
        group=rows(out/(series+".jsonl"))
        lookup={(s["sheet"],s["slot"]):s for s in group}
        assert len(lookup)==len(group)
        for s in group:
            assert s["id"] not in sites
            sites[s["id"]]=s
        for path in sorted((out/folder).glob("*.tsv")):
            notes.extend(parse(path,lookup))
    assert Counter(n["site_id"] for n in notes)==Counter({s:2 for s in sites})
    ordered=list(sites.values())
    write(out/"sites.jsonl",ordered)
    annotate(out,scans,regions,ordered,notes)
    reviews=[dict(scan=sites[r["site_id"]]["scan"],site_id=r["site_id"],reader=r["reader"],
                  box=interior(sites[r["site_id"]]),state="unresolved" if r["state"] in ("unobservable","unclear") else "inspected")
             for r in notes]
    write(out/"reviews.jsonl",reviews)
    report(out,scans,reviews)
    diagnostics(scans)
    join()
    summary={}
    for section in ("f","d"):
        labels=[r for r in rows(out/"comparisons.jsonl") if r["site_id"].startswith(section)]
        summary[section]=dict(states=Counter("/".join(sorted(x["states"])) for x in labels),
                              contacts=Counter("/".join(sorted(x["contacts"])) for x in labels),
                              mismatches=Counter(flag for x in labels for flag in x["flags"]),
                              linked_absences=sum(len(x["negative_ids"]) for x in labels))
    total=Counter()
    for row in rows(out/"areas.jsonl"):total.update(row["area_px"])
    summary["area_px"]=total
    summary["notes_with_slant_counts"]=sum(bool(r["slants"]) for r in notes)
    summary["notes_with_gap_estimates"]=sum(bool(r["gap_px"])for r in notes)
    print(json.dumps(summary,indent=2))
    (out/"summary.json").write_text(json.dumps(summary,indent=2)+"\n")

if __name__=="__main__":build()

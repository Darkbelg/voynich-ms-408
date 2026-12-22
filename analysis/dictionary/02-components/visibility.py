"""Carry forward original visibility bounds and context, keeping filter results intact."""
import csv
import gzip
from collections import defaultdict, Counter
from catalogue import (HERE, ROOT, ORIENT, Image, intersection, rows, write, table)
from passages import inputs

OUT=HERE/"extension"
MAP=ORIENT/"all"

def box(r):
    return [int(r[k])for k in ("x0","y0","x1","y1")]

def render():
    scans,regions,_,rings,repeats=inputs("extension")
    arcs={r["parent_id"]:r for r in table(MAP/"arcs.csv")}
    directory=OUT/"context"
    directory.mkdir(exist_ok=True)
    records=[]
    for key,r in regions.items():
        if r["state"]!="obscured" and key not in arcs:continue
        n=int(r["scan"])
        scan=scans[n]
        with Image.open(ROOT / scan["source"]) as im:
            x,y,a,b=box(r)
            context=[max(0,x-125),max(0,y-100),min(im.width,a+125),min(im.height,b+100)]
            im.crop(context).save(directory/(key+".png"))
        records.append(dict(parent_id=key,scan=n,panel=r["panel"],yale_id=r["image_id"],
            source=scan["source"],box=box(r),context_box=context,context=f"context/{key}.png",
            primary_view="../01-orientation/"+r["view"],state=r["state"],projection=arcs.get(key)))
    write(OUT/"context.jsonl",records)

def join():
    scans,regions,_,rings,repeats=inputs("extension")
    arcs={r["parent_id"]:r for r in table(MAP/"arcs.csv")}
    physical=table(MAP/"physical-repeats.csv")
    layout=defaultdict(list)
    for r in table(MAP/"coverage.csv"):
        n=int(r["scan"])
        if n in scans:layout[n].append(r)
    ledger=[]
    danger=defaultdict(list)
    for key,r in regions.items():
        n=int(r["scan"])
        if r["state"]=="obscured":danger[n].append((key,box(r)))
        ledger.append(dict(parent_id=key,scan=n,yale_id=r["image_id"],panel=r["panel"],box=box(r),
            ccw=float(r["ccw"]) if r["ccw"] else None,state=r["state"],alternative=r["alternative"],
            basis=r["basis"],duplicate=r["duplicate"],repeat_of=repeats.get(key),ring=rings.get(key),
            clipped_alternative=arcs.get(key)))
    write(OUT/"visibility.jsonl",ledger)
    # Keep physical contexts as whole warnings. No attempt at extrapolated registration.
    lower={"R1":["s157-005"],"R2":["s168-006","s168-007","s168-008"],"R3":["s170-008","s170-009"]}
    write(OUT/"exposures.jsonl",[dict(scan=int(r["scan"]),yale_id=r["image_id"],panel=r["panel"],
        physical_context=r["repeat"],box=box(r),ccw=int(r["ccw"]),note=r["check"],local_role=r["role"],
        combined_references=lower[r["repeat"]])for r in physical])
    # Layout-level coverage is separate from the disjoint close-inspection ledger.
    clipped=[]
    for site in rows(OUT/"sites.jsonl"):
        for row in layout[site["scan"]]:
            overlap=intersection(site["box"],box(row))
            if overlap and row["state"]!="inspected":
                clipped.append(dict(site_id=site["id"],box=overlap,state=row["state"],basis=row["basis"]))
    write(OUT/"site-warnings.jsonl",clipped)
    marked=[]
    with gzip.open(OUT/"traces.tsv.gz","rt") as f:
        for t in csv.DictReader(f,delimiter="\t"):
            for ident,area in danger[int(t["scan"])]:
                overlap=intersection(box(t),area)
                if overlap:marked.append(dict(id=t["id"],parent_id=t["parent_id"],overlap=overlap,obscured=ident))
    write(OUT/"trace-warnings.jsonl",marked)
    counts=Counter()
    for r in rows(OUT/"regions.jsonl"):counts.update(r["counts"])
    print("Measurements",counts)
    print("Site warning IDs",sorted({s["site_id"]for s in clipped}))
    print("Obscured trace envelopes",len(set(t["id"]for t in marked)))
    print("Record states",Counter(r["state"]for r in ledger))

if __name__=="__main__":
    import sys
    {"render":render,"join":join}[sys.argv[1]]()

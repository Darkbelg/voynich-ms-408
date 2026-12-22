"""Preserve both raw judgments. Exclude exact second exposures from the site table."""
import sys
import math
from catalogue import *

def parse(path,lookup):
    for line in path.read_text().splitlines():
        sh,num,state,contact,slants,gap,desc,alt=line.split("\t")
        key=int(sh),int(num)
        site=lookup[key]
        yield dict(site_id=site["id"],reader=path.stem,
                   state=dict(P="present",A="absent",U="unclear",X="unobservable")[state],
                   contact={"T":"touch","S":"separated","U":"unclear","-":"na"}[contact],
                   slants=[] if slants=="-" else list(map(int,slants.split(","))),
                   gap_px=None if gap=="-" else list(map(int,gap.split("-"))),
                   description=desc,alternative=alt,points={},sheet=key[0],slot=key[1])

def interior(s):
    # A rectangle inscribed in the turned target. A bounding box overclaims inspection.
    x,y=s["center"]
    if s["id"].startswith("d"):
        return [x-34,y-65,x+34,y+25]
    t=math.radians(s["ccw"] or 0)
    co,si=abs(math.cos(t)),abs(math.sin(t))
    w,h=(116,56) if co>=si else (56,116)
    f=min(116/(w*co+h*si),56/(w*si+h*co))
    a,b=int(w*f+1e-8),int(h*f+1e-8)
    return intersection(s["box"],[x-a,y-b,x+a,y+b])

def build(phase):
    scans,regions=release(phase)
    folder=HERE/phase
    fields=rows(folder/"fields.jsonl")
    close=rows(folder/"details.jsonl")+rows(folder/"extra.jsonl") if phase=="development" else []
    lookups=[{(s["sheet"],s["slot"]):s for s in series} for series in (fields,close)]
    sites={}
    for s in fields+close:
        if s["id"] in sites:continue
        if s["parent_id"] not in regions:
            assert s["parent_id"]==f's{s["scan"]:03}'
            regions[s["parent_id"]]=dict(scan=s["scan"])
        if s["id"].startswith("d"):
            s["box"]=interior(s)
        sites[s["id"]]=s
    notes=[]
    extra=[]
    seen=set()
    for path in sorted((folder/"readers").glob("*.tsv")):
        for record in parse(path,lookups[int(path.stem.startswith("close"))]):
            key=(record["site_id"],record["reader"])
            if key in seen:
                extra.append(record)
            else:
                notes.append(record)
                seen.add(key)
    assert all(n==2 for n in Counter(r["site_id"]for r in notes).values()) and len(notes)==2*len(sites)
    ordered=list(sites.values())
    write(folder/"sites.jsonl",ordered)
    write(folder/"duplicate-notes.jsonl",extra)
    annotate(folder,scans,regions,ordered,notes)
    reviews=[dict(scan=sites[r["site_id"]]["scan"],site_id=r["site_id"],reader=r["reader"],
                  box=interior(sites[r["site_id"]]),state="unresolved" if r["state"] in ("unobservable","unclear") else "inspected")
             for r in notes]
    write(folder/"reviews.jsonl",reviews)
    report(folder,scans,reviews)
    summary={}
    for section in ("f","d"):
        labels=[r for r in rows(folder/"comparisons.jsonl") if r["site_id"].startswith(section)]
        summary[section]=dict(states=Counter("/".join(sorted(x["states"])) for x in labels),
                              contacts=Counter("/".join(sorted(x["contacts"])) for x in labels),
                              mismatches=Counter(flag for x in labels for flag in x["flags"]),
                              linked_absences=sum(len(x["negative_ids"]) for x in labels))
    total=Counter()
    for row in rows(folder/"areas.jsonl"):total.update(row["area_px"])
    summary["area_px"]=total
    summary["fields_with_slant_counts"]=sum(bool(r["slants"]) for r in notes)
    summary["notes_with_gap_estimates"]=sum(bool(r["gap_px"]) for r in notes)
    summary["excluded_repeated_notes"]=len(extra)
    print(json.dumps(summary,indent=2))
    (folder/"summary.json").write_text(json.dumps(summary,indent=2)+"\n")

if __name__=="__main__":build(sys.argv[1])

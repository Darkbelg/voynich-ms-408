"""Look up independent observations or measured windows locally, emitting JSON lines."""
import argparse
import csv
import gzip
import json
from catalogue import HERE, rows
from traces import FIELDS

def search(path,scan=None,phrase=None,differ=False,minimum=None,all_views=False):
    if minimum:
        key,amount=minimum
        lookup={r["parent_id"]:r for r in rows(path/"regions.jsonl")}
        with gzip.open(path/"traces.tsv.gz","rt",encoding="utf-8") as f:
            for r in csv.DictReader(f,delimiter="\t"):
                if scan and int(r["scan"])!=scan:continue
                if not all_views and r["status"] in ("linked","possible_repeat"):continue
                if int(r[key])<amount:continue
                yield dict(id=r["id"],scan=int(r["scan"]),parent_id=r["parent_id"],panel=r["panel"],
                           yale_id=r["yale_id"],source=lookup[r["parent_id"]]["source"],
                           box=[int(r[k])for k in ("x0","y0","x1","y1")],status=r["status"],
                           ccw=float(r["ccw"]) if r["ccw"] else None,values={k:int(r[k]) for k in FIELDS})
    else:
        grouped={}
        for n in rows(path/"observations.jsonl"):
            grouped.setdefault(n["site_id"],[]).append(n)
        pairs={p["site_id"]:p for p in rows(path/"comparisons.jsonl")}
        for s in rows(path/"sites.jsonl"):
            if scan and s["scan"]!=scan:continue
            notes=grouped[s["id"]]
            pair=pairs[s["id"]]
            if differ and not any(k in pair["flags"] for k in ("states","contacts","slants","gaps")):continue
            if phrase and phrase.lower() not in json.dumps([notes,s["feature"]]).lower():continue
            yield dict(site=s,observations=notes,comparison=pair)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--phase",choices=["development","extension"],default="development")
    p.add_argument("--scan",type=int)
    p.add_argument("--text")
    p.add_argument("--differ",action="store_true")
    p.add_argument("--minimum",nargs=2,metavar=("FIELD","COUNT"),help=", ".join(FIELDS))
    p.add_argument("--all-views",action="store_true")
    a=p.parse_args()
    if a.minimum and (a.text or a.differ or a.minimum[0] not in FIELDS):p.error("choose either note filters or a numeric trace field")
    for record in search(HERE/a.phase,a.scan,a.text,a.differ,
                         (a.minimum[0],int(a.minimum[1])) if a.minimum else None,a.all_views):
        print(json.dumps(record,ensure_ascii=False))

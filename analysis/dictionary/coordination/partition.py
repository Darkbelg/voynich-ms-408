"""Build the visual dictionary split from metadata alone, before the reading teams begin."""
import csv, hashlib
from pathlib import Path
from collections import defaultdict
here = Path(__file__).resolve().parent
root = here.parents[2]
def records(path):
    with (root/path).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))
old = records("analysis/reconstruction/10-checks/split.csv")
views = records("index.csv")
panels = records("inventory/panels.csv")
groups = defaultdict(list)
for row in old:
    groups[row["group"]].append(int(row["scan"]))
seen = {int(row["scan"]) for row in old if row["split"]=="test"}
seen.update(int(row["scan"]) for name in ("pilot","reserve") for row in records("analysis/ink-pilot/"+name+".csv"))
seen.update([51,93,114,130,142,145,147,157,159,203])
# Deliberate exceptions for orientation and folded/label layouts. Keep linked views together.
reserve = {"G133", "G167"}
for lo, hi, count in [(5,60,4),(61,104,3),(105,120,1),(135,152,2),(185,204,2)]:
    choices = [g for g,v in groups.items() if len(v)==2 and lo<=min(v) and max(v)<=hi and seen.isdisjoint(v)]
    assert len(choices)>=count
    for i in range(count):
        bucket = choices[len(choices)*i//count:len(choices)*(i+1)//count]
        reserve.add(min(bucket,key=lambda g:hashlib.sha256(("MS408-dictionary-v1:"+g).encode()).digest()))
assert len(reserve)==14 and reserve<=set(groups)
assign = {n:("reserve" if g in reserve else "development") for g,nums in groups.items() for n in nums}
assert set(assign)==set(range(1,214))=={int(x["order"]) for x in views}=={int(x["scan"]) for x in panels}
assert len(old)==len(views)==213 and len(panels)==244
def save(name,keys,items):
    with (here/name).open("x",newline="",encoding="utf8") as file:
        w=csv.DictWriter(file,fieldnames=keys,extrasaction="ignore")
        w.writeheader()
        w.writerows(items)
save("split.csv",["scan","group","split"],[dict(row,split=assign[int(row["scan"])]) for row in old])
for kind in ("development","reserve"):
    relevant = [row for row in panels if assign[int(row["scan"])]==kind]
    save(kind+".csv",["scan","panel","left","top","right","bottom"],relevant)
    print(kind,len(set(row["scan"] for row in relevant)),len(relevant))
print(sorted(reserve))
print([i for i in assign if assign[i]=="reserve"])

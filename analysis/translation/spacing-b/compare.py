"""Reconcile the frozen description with the current shared visual inventory."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
CURRENT = HERE.parents[2]/'analysis/dictionary/10-review/visual/symbols/current'
TARGETS = [*range(10006001,10006006),*range(89002028,89002033),*range(179105001,179105005)]
NEARBY = [(10004001,10004005),(10008001,10008003),(89002025,89002027),
          (89001034,89001038),(89003024,89003026),(179104001,179104004),(179106001,179106006)]

def read(file):
    with file.open() as stream:
        yield from csv.DictReader(stream,delimiter='\t')

first = list(read(HERE/'first.tsv'))
assert len(TARGETS)==len(first)
all_ink = TARGETS+[n for a,b in NEARBY for n in range(a,b+1)]
selected = set(map(str,all_ink))
forms = [r for r in read(CURRENT/'locations.tsv') if r['ink'] in selected]
lookup = {r['ink']:r for r in forms}
assert len(forms) == len(lookup) == len(selected)
key = {r['code'] for r in read(CURRENT/'key.tsv')}
held = {r['ink'] for r in read(CURRENT/'held.tsv')}
words = {w['word']:w for w in read(CURRENT/'words.tsv') if w['scan'] in ('10','89','179')}
records = []
for number,ink in enumerate(all_ink):
    f = lookup[str(ink)]
    assert f['ink'] not in held and f['code'] in key
    w = words[f['word']]
    assert f['ink'] in w['ink'].split()
    if number<len(first):
        obs = first[number]
        assert obs['scan']==f['scan']
        lo,hi = map(int,obs['estimated_x_body'].split('–'))
        left,_,right,_ = map(int,f['box'].split())
        assert lo<right and left<hi
        fit = obs['guide_fit']
    else:
        fit = 'neighbour'
    records.append(dict(initial=fit,**f,before_run=w['before'],after_run=w['after'],run_status=w['status']))
with (HERE/'book.tsv').open('w') as stream:
    writer=csv.DictWriter(stream,fieldnames=records[0].keys(),delimiter='\t',lineterminator='\n')
    writer.writeheader()
    writer.writerows(records)
print(f"Verified {len(first)} target and {len(records)-len(first)} neighbouring positions")

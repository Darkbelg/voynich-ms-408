"""Cross-reference the initial readings against the current shared visual inventory."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
CURRENT = HERE.parents[2]/'analysis/dictionary/10-review/visual/symbols/current'
TARGETS = [*range(25011005,25011011),*range(106006007,106006014),*range(184007003,184007009)]
NEARBY = [(25009003,25009006),(25011001,25011004),(25011011,25011015),
          (25013007,25013011),(106005007,106005008),(106005013,106005013),
          (106006005,106006006),(106006014,106006018),(106007005,106007008),
          (184006001,184006012),(184007001,184007002),(184007009,184007011),
          (184008001,184008011)]

def rows(path):
    with path.open() as f:
        yield from csv.DictReader(f,delimiter='\t')

first = list(rows(HERE/'first.tsv'))
assert len(TARGETS)==len(first)
all_ink = TARGETS+[n for a,b in NEARBY for n in range(a,b+1)]
selected = set(map(str,all_ink))
forms = [r for r in rows(CURRENT/'locations.tsv') if r['ink'] in selected]
lookup = {r['ink']:r for r in forms}
assert len(forms) == len(lookup) == len(selected)
key = {r['code'] for r in rows(CURRENT/'key.tsv')}
held = {r['ink'] for r in rows(CURRENT/'held.tsv')}
words = {w['word']:w for w in rows(CURRENT/'words.tsv') if w['scan'] in ('25','106','184')}
records = []
for number,ink in enumerate(all_ink):
    f = lookup[str(ink)]
    assert f['ink'] not in held and f['code'] in key
    w = words[f['word']]
    assert f['ink'] in w['ink'].split()
    if number<len(first):
        obs = first[number]
        assert obs['scan']==f['scan']
        lo,hi = map(int,obs['estimated_x'].split('–'))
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

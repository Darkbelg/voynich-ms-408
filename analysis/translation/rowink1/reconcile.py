"""Cross-reference saved observations against the visual book's current inventory."""
from pathlib import Path
import csv

HERE = Path(__file__).resolve().parent
CURRENT = HERE.parents[2]/'analysis/dictionary/10-review/visual/symbols/current'
TARGETS = {'right':(176028001,176028006),'text':(176031035,176031040),
           'left':(176024001,176024004),'middle':(176030026,176030030)}
NEIGHBOURS = [(176023001,176023005), (176025001,176025009), (176027001,176027004),
              (176030022,176030025), (176030031,176030035), (176030036,176030041),
              (176031032,176031034)]

def rows(path):
    with path.open() as f:
        yield from csv.DictReader(f, delimiter='\t')

def save(name, table):
    with (HERE/name).open('w') as f:
        writer=csv.DictWriter(f, fieldnames=table[0].keys(),delimiter='\t',lineterminator='\n')
        writer.writeheader()
        writer.writerows(table)

first = list(rows(HERE/'first.tsv'))
ids = [(name, ink) for name, (a,b) in TARGETS.items() for ink in range(a,b+1)]
assert [name for name,ink in ids] == [r['location'] for r in first]
assert len(NEIGHBOURS) == len(list(rows(HERE/'neighbours.tsv')))
ids += [(f'neighbours.tsv row {i}', ink) for i,(a,b) in enumerate(NEIGHBOURS,2) for ink in range(a,b+1)]
selected = {str(ink) for name,ink in ids}
assert len(selected) == len(ids)
locations = [r for r in rows(CURRENT/'locations.tsv') if r['ink'] in selected]
assert len(locations)==len(ids)
lookup = {r['ink']:r for r in locations}
words = {r['word']:r for r in rows(CURRENT/'words.tsv') if r['scan']=='176'}
key = {r['code'] for r in rows(CURRENT/'key.tsv')}
held = {r['ink'] for r in rows(CURRENT/'held.tsv')}
records=[]
for n,(name,ink) in enumerate(ids):
    r = lookup[str(ink)]
    assert r['scan']=='176' and r['ink'] not in held and r['code'] in key
    w = words[r['word']]
    assert r['ink'] in w['ink'].split()
    if n < len(first):
        observation=first[n]
        independent=observation['fit']
        evidence=observation['evidence_and_division']
    else:
        independent=evidence=''
    records.append(dict(site=name,independent=independent,evidence=evidence,**r,
        before_word=w['before'],after_word=w['after'],run_status=w['status']))
save('locations.tsv',records)
print(f"Verified {len(first)} target and {len(records)-len(first)} neighbouring positions on f99v")

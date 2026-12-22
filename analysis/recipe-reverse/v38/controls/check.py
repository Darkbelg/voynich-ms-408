"""Reproduce the nine V38 name comparisons on existing recipe records."""
import csv
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
ANALYSIS = HERE.parents[2]


def read(path):
    with path.open(encoding='utf-8-sig', newline='') as handle:
        return list(csv.DictReader(handle, delimiter='\t'))


def key(g):
    # As in the previous test, "henbane" may be less precise than the drawing's name.
    return {'Black henbane':'henbane'}.get(g['name'],g['name'].lower())


pair = read(HERE.parent/'pair.tsv')
gallery = read(ANALYSIS/'visualize-roots/plant-names.tsv')
names = [[r for r in gallery if r['view']==p['plant']] for p in pair]
assert list(map(len,names)) == [3,3]
info = read(ANALYSIS/'recipe-parallels/test/lists.tsv')
multi = {r['id'] for r in info if r['complete']=='yes' and int(r['n_botanical'])>=2}
twos = {r['id'] for r in info if r['id'] in multi and r['n_botanical']=='2'}
assert (len(info),len(multi),len(twos)) == (392,287,44)
vocab = read(HERE.parents[1]/'coverage/vocabulary.tsv')
grid = []
for left, right in product(*names):
    L, R = ({r['recipe'] for r in vocab if r['key']==key(g)} for g in (left,right))
    both = L & R
    grid.append(dict(left_name=left['name'],right_name=right['name'],left_lists=len(L),right_lists=len(R),
                     shared=len(both),closed_multi=len(both & multi),two_plants=len(both & twos),
                     record_ids=' '.join(sorted(both))))
assert {r['record_ids'] for r in grid if r['shared']} == {'trotula-01','salerno-11'}
with (HERE/'gallery.tsv').open('w', encoding='utf-8', newline='') as handle:
    writer = csv.DictWriter(handle, fieldnames=list(grid[0]), delimiter='\t', lineterminator='\n')
    writer.writeheader()
    writer.writerows(grid)

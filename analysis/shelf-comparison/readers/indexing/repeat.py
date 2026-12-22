"""Test four bands from f.99r against adjoining blocks and three star pages."""
import csv
from collections import defaultdict
from pathlib import Path

directory = Path(__file__).resolve().parents[3] / 'dictionary/10-review/visual/symbols/current'
def rows(name):
    with (directory / (name + '.tsv')).open() as source:
        for record in csv.DictReader(source, delimiter='\t'):
            if int(record['scan']) in {175,183,184,185}:
                yield record

locations = defaultdict(list)
for loc in rows('locations'):
    locations[loc['word']].append(loc)
words = {int(row['word']):row for row in rows('words') if row['status']=='comparable'}
labels = [w for w in words if 17510101<=w<=17513401]
blocks = [[w for w in words if low<=w<high] for low,high in
          [(17500101,17500501),(17500501,17500901),(17500901,17501301),(17501301,17501901),(18300000,18600000)]]
def signature(w, strict):
    ls = locations[str(w)]
    assert [l['ink'] for l in ls] == words[w]['ink'].split(), w
    fields = ['code','slants'] + (['variant','return_variant','tentative','contact'] if strict else [])
    return tuple(tuple(l[f] for f in fields) for l in ls)
if __name__ == '__main__':
    print(len(labels), [len(b) for b in blocks])
    for strict in (True,False):
        print('Keep variants, contacts and tentative status',strict)
        keys = {w:signature(w,strict) for w in labels + sum(blocks,[])}
        for w in labels:
            key=keys[w]
            for n in (0,1):
                if n and len(key)<5:
                    continue
                target=key[:len(key)-n]
                hits=[[v for v in b if keys[v]==target] for b in blocks]
                if any(hits):
                    print(w, len(key), 'trim',n,hits)


    from itertools import permutations
    from collections import Counter
    bands=[[w for w in labels if lo<=w<hi] for lo,hi in
           [(17510101,17511501),(17511501,17512401),(17512401,17513301),(17513301,17513501)]]
    print('Labels per band:',list(map(len,bands)),
          'at least five groups:',sum(len(keys[w])>=5 for w in labels))
    for strict in (True,False):
        targets=[{signature(w,strict) for w in block} for block in blocks[:4]]
        counts=[[sum(signature(w,strict) in target for w in band) for target in targets] for band in bands]
        print('Bands by block',counts)
        print('Distribution for all assignments:',
              Counter(sum(counts[b][t] for b,t in enumerate(p)) for p in permutations(range(4))))

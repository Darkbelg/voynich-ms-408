"""Line-ups for the tier B plant names, in the same form and with the same rules as lineups_ms.py. Key design/lineups-b.tsv"""
import csv, random
import numpy as np
from blindid import A, Deck, load, matrix, reader_agreement
from calibrate import weights
from ms_fit import judge
from trials import build
SEED = 20261230
def main():
    dd = load('readers/deck/[ab]-*.tsv'); cited = {r['id'] for r in csv.DictReader(open(A / 'design/deck.tsv'), delimiter='\t') if r['fresh'] == 'cited'}; D = Deck(dd, cited); w = weights(D, None, reader_agreement(dd)); T = D.tensor(); ms = load('readers/ms/[ab]-*.tsv'); out, skip = [], []
    def panel(n):
        o, seen = [], set()
        for i in range(len(D.ids)):
            if D.name[i] == n and D.fam[i] not in seen: seen.add(D.fam[i]); o.append(A / f'packets/deck/{D.ids[i]}.jpg')
        return o[:2]
    for r in csv.DictReader(open(A / 'results/plant-b.tsv'), delimiter='\t', quoting=csv.QUOTE_NONE):
        c, d, n = r['claim'], r['drawing'], r['name']
        if n not in D.names: skip.append(c); continue
        s = judge(D, matrix(ms, [d])[0], w, T)[0]; others = [D.names[k] for k in np.argsort(-np.nan_to_num(s, nan=-1e9)) if D.names[k] != n][:5]
        out.append({'tid': 'x', 'kind': 'plant', 'target': A / f'packets/drawings/{d}.jpg', 'options': [panel(x) for x in [n] + others], 'claimed': 0, 'truth': '?', 'meta': {'claim': c, 'drawing': d, 'name': n, 'options': [n] + others}})
    random.Random(SEED).shuffle(out)
    for i, t in enumerate(out): t['tid'] = f'B{i+1:03}'
    k = build(out, 'design/lineups-b.tsv', SEED); print(len(k), 'line-ups; no fresh picture for', skip)
if __name__ == '__main__': main()

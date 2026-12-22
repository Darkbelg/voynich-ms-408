"""Line-ups for the claimed plant names: the MS 408 drawing, the claimed plant and the five other plants that fit its coded sheet best. Same form and same rules as the controls.
Pictures the project already cited for a claim are not in the panels ('cited' in deck.tsv). Run after the lock, when readers/ms is complete."""
import csv, sys
import numpy as np
from blindid import A, Deck, load, matrix, reader_agreement
from calibrate import weights
from ms_fit import judge
from trials import build
SEED = 20261224
def main():
    dd = load('readers/deck/[ab]-*.tsv'); cited = {r['id'] for r in csv.DictReader(open(A / 'design/deck.tsv'), delimiter='\t') if r['fresh'] == 'cited'}; D = Deck(dd, cited); w = weights(D, None, reader_agreement(dd)); T = D.tensor(); ms = load('readers/ms/[ab]-*.tsv')
    num = {int(r['name_no']): r['name'] for r in csv.DictReader(open(A / 'design/deck.tsv'), delimiter='\t')}; out = []
    def panel(n):
        o, seen = [], set()
        for i in range(len(D.ids)):
            if D.name[i] == n and D.fam[i] not in seen: seen.add(D.fam[i]); o.append(A / f'packets/deck/{D.ids[i]}.jpg')
        return o[:2]
    C = [(r['id'], r['id'][4:], num.get(int(r['id'][1:3]))) for r in csv.DictReader(open(A / 'design/claims.tsv'), delimiter='\t') if r['type'] == 'P' and len(r['id']) == 8 and r['id'][1:3].isdigit()]; skip = []
    for c, d, n in C:
        if n is None or n not in D.names or d not in ms: skip.append(c); continue
        s = judge(D, matrix(ms, [d])[0], w, T)[0]; others = [D.names[k] for k in np.argsort(-np.nan_to_num(s, nan=-1e9)) if D.names[k] != n][:5]
        out.append({'tid': 'x', 'kind': 'plant', 'target': A / f'packets/drawings/{d}.jpg', 'options': [panel(x) for x in [n] + others], 'claimed': 0, 'truth': '?', 'meta': {'claim': c, 'drawing': d, 'name': n, 'options': [n] + others}})
    import random; random.Random(SEED).shuffle(out)
    for i, t in enumerate(out): t['tid'] = f'P{i+1:03}'
    k = build(out, 'design/lineups-ms.tsv', SEED); print(len(k), 'line-ups; no fresh picture for', skip)
if __name__ == '__main__': main()

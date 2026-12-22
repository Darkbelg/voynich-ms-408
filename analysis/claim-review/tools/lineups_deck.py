"""Control line-ups from the deck: 60 where the right plant is among the six (T) and 60 where it is left out (F).
The other options are the names whose pictures fit the coded description best, so a wrong option always looks good. Seeded; opens no MS 408 file."""
import random, sys
import numpy as np
from blindid import A, Deck, QS, load, reader_agreement
from fit import crossfit
from trials import build
SEED = 20261221
def panel(D, name, without):
    """up to two pictures of a plant from two families other than the target's; two-reader pictures only"""
    out, seen = [], set()
    for i, (n, f) in enumerate(zip(D.name, D.fam)):
        if n == name and f != without and f not in seen: seen.add(f); out.append(A / f'packets/deck/{D.ids[i]}.jpg')
    return out[:2]
if __name__ == '__main__':
    desc = load('readers/deck/[ab]-*.tsv'); D = Deck(desc); T = D.tensor(); S, Pm, ki, B = crossfit(D, T, reader_agreement(desc)); rng = random.Random(SEED)
    pool = [i for i in range(len(ki)) if not np.isnan(S[i, ki[i]])]; rng.shuffle(pool); seen, pick = {}, []
    for i in pool:
        if seen.get(D.name[i], 0) < 1: seen[D.name[i]] = 1; pick.append(i)
    pick = pick[:120]; out = []
    for j, i in enumerate(pick):
        truth = j % 2 == 0; order = [k for k in np.argsort(-np.nan_to_num(S[i], nan=-1e9)) if k != ki[i] and panel(D, D.names[k], D.fam[i])]
        names = ([ki[i]] + order[:5]) if truth else order[:6]
        out.append({'tid': f'T{j+1:03}', 'kind': 'plant', 'target': A / f'packets/deck/{D.ids[i]}.jpg', 'options': [panel(D, D.names[k], D.fam[i]) for k in names], 'claimed': 0, 'truth': 'T' if truth else 'F', 'meta': {'picture': D.ids[i], 'name': str(D.name[i]), 'options': [D.names[k] for k in names]}})
    k = build(out, 'design/lineups-deck.tsv', SEED); print(len(k), 'line-ups', sum(x['truth'] == 'T' for x in k), 'with the right plant')

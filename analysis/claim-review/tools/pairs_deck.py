"""Control trials with single pictures as options. C: a known copy of the target (same book family) is among the six. S: the same plant from an unrelated family is.
N: neither is. The other options are the pictures whose coded descriptions agree best with the target's. Seeded; opens no MS 408 file."""
import csv, random
import numpy as np
from blindid import A, Deck, QI, QS, load, reader_agreement, answered
from calibrate import weights
from trials import build
SEED = 20261222
def likeness(X, w):
    """pictures x pictures: weighted agreement of coded sheets over the questions both answer, against the chance agreement on each question"""
    a = answered(X); tot = np.zeros((len(X), len(X))); W = np.zeros_like(tot)
    for q in np.flatnonzero(w > 0):
        x = X[:, QI == q]; p = x.sum(0) / max(x.sum(), 1e-9); r = 1 / np.sqrt(p + .05); y = x * r; ok = (a[:, q][:, None] > 0) & (a[:, q][None] > 0); g = y @ y.T; tot += w[q] * np.where(ok, g - g[ok].mean(), 0); W += w[q] * ok
    return tot / np.maximum(W, 1e-9)
if __name__ == '__main__':
    desc = load('readers/deck/[ab]-*.tsv'); D = Deck(desc); w = weights(D, None, reader_agreement(desc)); L = likeness(D.X, w); np.fill_diagonal(L, -9); rng = random.Random(SEED); n = len(D.ids); im = lambda i: A / f'packets/deck/{D.ids[i]}.jpg'
    cop = [(i, j) for i in range(n) for j in range(i + 1, n) if D.name[i] == D.name[j] and D.fam[i] == D.fam[j]]; rng.shuffle(cop); same = [(i, j) for i in range(n) for j in range(n) if D.name[i] == D.name[j] and D.fam[i] != D.fam[j]]; rng.shuffle(same)
    out, usedn = [], {}
    def foils(i, k): return [int(j) for j in np.argsort(-L[i]) if D.name[j] != D.name[i]][:k]
    for i, j in cop: out.append(('C', i, j))
    for i, j in same:
        if usedn.get(D.name[i], 0) < 1 and sum(t == 'S' for t, *_ in out) < 32: usedn[D.name[i]] = 1; out.append(('S', i, j))
    rest = [i for i in range(n)]; rng.shuffle(rest)
    for i in rest:
        if usedn.get(D.name[i], 0) < 1 and sum(t == 'N' for t, *_ in out) < 32: usedn[D.name[i]] = 1; out.append(('N', i, None))
    rng.shuffle(out); T = []
    for q, (t, i, j) in enumerate(out):
        o = ([j] if j is not None else []) + foils(i, 6); o = o[:6]; T.append({'tid': f'S{q+1:03}', 'kind': 'pair', 'target': im(i), 'options': [[im(k)] for k in o], 'claimed': 0, 'truth': t, 'meta': {'picture': D.ids[i], 'name': str(D.name[i]), 'options': [D.ids[k] for k in o], 'option_names': [str(D.name[k]) for k in o]}})
    k = build(T, 'design/pairs-deck.tsv', SEED); print(len(k), {t: sum(x['truth'] == t for x in k) for t in 'CSN'})

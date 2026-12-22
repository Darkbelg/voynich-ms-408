"""Turn the coded score into a calibrated chance, using labelled pictures only.
For a drawing the chance of name k among all names is softmax(b * score). b and the question weights are fitted on one half of the plants and tested on the other half.
uv run --with numpy python3 tools/fit.py            calibration report
import: chances(X, D, w, b)"""
import json, sys
import numpy as np
from blindid import A, Deck, QS, QI, load, reliability, reader_agreement
from calibrate import SEED, weights
def soft(S, b):
    Z = b * S; Z = np.where(np.isnan(Z), -np.inf, Z); Z -= Z.max(1, keepdims=True); E = np.exp(Z); return E / E.sum(1, keepdims=True)
def true_index(D): return np.array([D.names.index(n) for n in D.name])
def fit_b(S, ki):
    ok = ~np.isnan(S[np.arange(len(ki)), ki]); best = (1e9, 0)
    for b in np.arange(.05, 4, .05):
        p = soft(S[ok], b)[np.arange(ok.sum()), ki[ok]]; best = min(best, (-np.log(p + 1e-12).mean(), b))
    return best[1]
def crossfit(D, T, ag):
    rng = np.random.default_rng(SEED); half = dict(zip(D.names, rng.permutation(len(D.names)) % 2)); h = np.array([half[n] for n in D.name]); ki = true_index(D); S = np.full(T.shape[:2], np.nan); Pm = np.zeros_like(S); B = []
    for s in (0, 1):
        w = weights(D, h == s, ag); q = (T * w).sum(2); b = fit_b(q[h == s], ki[h == s]); m = h != s; S[m] = q[m]; Pm[m] = soft(q[m], b); B.append(b)
    return S, Pm, ki, B
if __name__ == '__main__':
    desc = load('readers/deck/[ab]-*.tsv'); D = Deck(desc); T = D.tensor(); ag = reader_agreement(desc)
    if not any(len(v) == 2 for v in desc.values()): ag = [(1, 1, 0)] * len(QS)
    S, Pm, ki, B = crossfit(D, T, ag); n = np.arange(len(ki)); ok = ~np.isnan(S[n, ki]); print('pictures', len(ki), 'with a reference elsewhere', ok.sum(), 'b', B)
    S, Pm, ki = S[ok], Pm[ok], ki[ok]; n = np.arange(len(ki)); C = (~np.isnan(S)).sum(1); rank = 1 + np.nansum(S > S[n, ki][:, None], 1)
    print(f'right name first {np.mean(rank==1):.3f}, in first 5 {np.mean(rank<=5):.3f}, first 10 {np.mean(rank<=10):.3f}, first 20 {np.mean(rank<=20):.3f}; below half of the list {np.mean(rank>C/2):.3f}; candidates {int(np.median(C))}')
    print('rank that 80, 90, 95 % of right names reach:', [int(np.quantile(rank, q)) for q in (.8, .9, .95)])
    top = Pm.max(1); hit = Pm.argmax(1) == ki; print('is the stated chance honest? (chance of the best-fitting name -> how often it is right)')
    for a, b in ((0, .05), (.05, .1), (.1, .2), (.2, .4), (.4, .6), (.6, .8), (.8, 1.01)):
        m = (top >= a) & (top < b)
        if m.sum(): print(f'  {a:.2f}-{b:.2f}: {m.sum():3} pictures, stated {top[m].mean():.2f}, right {hit[m].mean():.2f}')
    fam = D.fam[ok]; print('right name first, by book family:', {f: (round(float((rank[fam == f] == 1).mean()), 2), int((fam == f).sum())) for f in sorted(set(fam))})

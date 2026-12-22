"""What share of the claimed names could be right? Compares their ranks on the coded sheet with the ranks of right names and of wrong names picked for their look. One statement about the whole set.
uv run --with numpy python3 tools/share.py"""
import csv
import numpy as np
from blindid import A, Deck, QS, load, reader_agreement
from fit import crossfit
if __name__ == '__main__':
    R = [r for r in csv.DictReader(open(A / 'results/plant-fit.tsv'), delimiter='\t') if r['rank']]; x = np.array([int(r['rank']) / int(r['of']) for r in R]); desc = load('readers/deck/[ab]-*.tsv'); D = Deck(desc); T = D.tensor(); S, P, ki, B = crossfit(D, T, reader_agreement(desc)); n = (~np.isnan(S)).sum(1); ok = np.flatnonzero(~np.isnan(S[np.arange(len(ki)), ki])); right = np.array([(1 + np.nansum(S[i] > S[i, ki[i]])) / n[i] for i in ok])
    rng = np.random.default_rng(20261221); wrong = {'names drawn at random': rng.uniform(0, 1, 20000)}; W = []
    for i in ok:
        c = np.flatnonzero(~np.isnan(S[i])); c = c[c != ki[i]]
        for _ in range(20):
            q = rng.choice(len(QS), 8, replace=False); j = c[np.argmax(T[i][c][:, q].sum(1))]; W.append((1 + np.nansum(S[i] > S[i, j])) / n[i])
    wrong['names picked for eight features'] = np.array(W); edges = np.array([0, .02, .05, .1, .2, .35, .5, .75, 1.0001]); h = lambda v: np.histogram(v, edges)[0]
    o = h(x); print('claims', len(x), '| rank share: best tenth', f'{(x <= .1).mean():.2f}', 'lower half', f'{(x > .5).mean():.2f}', '| right names in the deck: best tenth', f'{(right <= .1).mean():.2f}', 'lower half', f'{(right > .5).mean():.2f}')
    pr = (h(right) + .5) / (len(right) + 4)
    for k, v in wrong.items():
        pw = (h(v) + .5) / (len(v) + 4); g = np.arange(0, 1.001, .01); L = np.array([(o * np.log(a * pr + (1 - a) * pw)).sum() for a in g]); post = np.exp(L - L.max()); post /= post.sum(); cdf = post.cumsum(); print(f'if wrong names are {k}: best share of right names {g[L.argmax()]:.2f}, 90 % range {g[np.searchsorted(cdf, .05)]:.2f} to {g[np.searchsorted(cdf, .95)]:.2f}; rank best tenth of such wrong names {(v <= .1).mean():.2f}')

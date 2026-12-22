"""How often does a right name, and a wrong name picked for its look, pass a test on features nobody used? (AMENDMENTS.md A2)
Plants are split into two halves by a fixed seed: question weights and the pass mark come from half 1, the pass rates are measured on half 2, and the reverse.
uv run --with numpy python3 tools/calibrate.py [USED_SET_SIZE]"""
import json, sys
from pathlib import Path
import numpy as np
from blindid import A, Deck, QS, load, reliability, reader_agreement
SEED, DRAWS = 20261221, 40
def weights(D, sub, agree):
    r = reliability(D, sub); w = np.array([max(0, (s - d) / (1 - d + 1e-9)) if n >= 20 else 0 for s, d, n in r]); w[np.array([a[0] for a in agree]) < .6] = 0
    return w / w.max()
def trials(D, T, w, sel, size, rng, wide=False):
    """For each selected picture and draw: percentile of the true and of the searched wrong name on unused questions, and score margins"""
    ki = np.array([D.names.index(n) for n in D.name]); S = T * w; out = []; live = np.flatnonzero(w > 0)
    for i in sel:
        if np.isnan(S[i, ki[i], 0]): continue
        cand = np.flatnonzero(~np.isnan(S[i, :, 0])); wrong = cand[cand != ki[i]]
        for _ in range(DRAWS):
            used = rng.choice(len(QS), size=min(size, len(QS) - 6), replace=False); un = np.setdiff1d(live, used)
            pick = S[i][wrong].sum(1) if wide else S[i][wrong][:, used].sum(1); j = wrong[np.argmax(pick)]; u = S[i][:, un].sum(1)
            field = u[cand]; pct = lambda v: (field < v).mean() + .5 * (field == v).mean()
            out.append((i, pct(u[ki[i]]), pct(u[j]), u[ki[i]], u[j]))
    return np.array(out)
if __name__ == '__main__':
    size = int(sys.argv[1]) if len(sys.argv) > 1 else 14
    desc = load('readers/deck/[ab]-*.tsv'); D = Deck(desc); T = D.tensor(); ag = reader_agreement(desc)
    if not any(len(v) == 2 for v in desc.values()): ag = [(1, 1, 0)] * len(QS)
    rng = np.random.default_rng(SEED); half = dict(zip(D.names, rng.permutation(len(D.names)) % 2)); h = np.array([half[n] for n in D.name]); res = {}
    for mode in ('narrow', 'wide'):
        P = [];
        for s in (0, 1):
            w = weights(D, h == s, ag); tr = trials(D, T, w, np.flatnonzero(h == s), size, rng, mode == 'wide'); te = trials(D, T, w, np.flatnonzero(h != s), size, rng, mode == 'wide')
            cut = np.quantile(tr[:, 2], .9); P.append((cut, (te[:, 1] > cut).mean(), (te[:, 2] > cut).mean(), te)); low = np.quantile(tr[:, 1], .1)
            print(f'{mode:6} half {s}: pass mark {cut:.3f} | true names pass {P[-1][1]:.2f}, searched wrong names pass {P[-1][2]:.2f} | fail mark {low:.3f}: true below {(te[:,1]<low).mean():.2f}, wrong below {(te[:,2]<low).mean():.2f}')
        te = np.concatenate([p[3] for p in P]); print('   bands of the percentile: share of true names / wrong names')
        for a, b in ((0, .25), (.25, .5), (.5, .75), (.75, .9), (.9, .97), (.97, 1.01)):
            t, r = ((te[:, 1] >= a) & (te[:, 1] < b)).mean(), ((te[:, 2] >= a) & (te[:, 2] < b)).mean(); print(f'   {a:.2f}-{b:.2f}  {t:.2f} / {r:.2f}  ratio {t/max(r,1e-9):.2f}')

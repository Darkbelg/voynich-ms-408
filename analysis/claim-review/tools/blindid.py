"""Score coded descriptions against labelled medieval pictures (AMENDMENTS.md A1, A2).
Every labelled picture is treated as an unknown: its own book family is taken out and all plants are ranked by fit.
Opens no picture and reads no MS 408 file. Run: uv run --with numpy python3 tools/blindid.py"""
import csv, glob, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
A = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(A / 'tools'))
from check_gq import V, rows
QS = [q for q in V if q not in ('extra',)]                      # an animal or face is not a plant feature
OPT = [(q, o) for q in QS for o in V[q].split()]; IX = {x: i for i, x in enumerate(OPT)}
QI = np.array([QS.index(q) for q, _ in OPT]); SMOOTH = 2.0
def load(pattern):
    """id -> list of coded rows, one per reader"""
    out = defaultdict(list)
    for f in sorted(glob.glob(str(A / pattern))):
        for r in rows(f)[0]: out[r['id']].append(r)
    return out
def matrix(desc, ids):
    X = np.zeros((len(ids), len(OPT)))
    for i, k in enumerate(ids):
        for r in desc[k]:
            for q in QS:
                j = IX.get((q, r[q].rstrip('?')))
                if j is not None: X[i, j] += 1 / len(desc[k])
    return X
def answered(X): return np.stack([X[:, QI == q].sum(1) for q in range(len(QS))], 1)
class Deck:
    def __init__(self, desc, drop=()):
        D = [r for r in csv.DictReader(open(A / 'design/deck.tsv'), delimiter='\t') if r['id'] in desc and r['id'] not in drop]
        self.ids = [r['id'] for r in D]; self.fam = np.array([r['family'] for r in D]); self.name = np.array([r['name'] for r in D])
        self.names = sorted(set(self.name)); self.X = matrix(desc, self.ids); self.w = np.ones(len(QS))
    def ratio(self, without=None, drop=()):
        """names x options: log(share among the plant's pictures / share in the deck), families weighted equally"""
        keep = np.array([f != without and i not in drop for f, i in zip(self.fam, self.ids)])
        R = np.zeros((len(self.names), len(OPT))); n = np.zeros((len(self.names), len(QS))); has = np.zeros(len(self.names), int)
        for k, nm in enumerate(self.names):
            m = keep & (self.name == nm); fs = sorted(set(self.fam[m])); has[k] = len(fs)
            for f in fs: R[k] += self.X[m & (self.fam == f)].mean(0)
        n = answered(R); tot = R.sum(0); base = (tot + .25) / (answered(tot[None])[0][QI] + .25 * np.bincount(QI)[QI])
        return np.log((R + SMOOTH * base) / (n[:, QI] + SMOOTH) / base), has
    def tensor(self):
        """pictures x names x questions, each picture scored without its own family; names with no other family are nan"""
        T = np.full((len(self.ids), len(self.names), len(QS)), np.nan)
        for f in sorted(set(self.fam)):
            L, has = self.ratio(f)
            for i in np.flatnonzero(self.fam == f):
                s = self.X[i] * L; t = np.stack([s[:, QI == q].sum(1) for q in range(len(QS))], 1); t[has == 0] = np.nan; T[i] = t
        return T
def reliability(D, subset=None):
    """per question: agreement of two pictures of one plant from different families, beyond that of different plants"""
    X = D.X; ans = answered(X); w = []
    idx = np.arange(len(D.ids)) if subset is None else np.flatnonzero(subset)
    same = (D.name[idx][:, None] == D.name[idx][None]) & (D.fam[idx][:, None] != D.fam[idx][None]); diff = (D.name[idx][:, None] != D.name[idx][None]) & (D.fam[idx][:, None] != D.fam[idx][None])
    out = []
    for q in range(len(QS)):
        x = X[idx][:, QI == q]; a = ans[idx][:, q]; ok = (a[:, None] > 0) & (a[None] > 0); g = x @ x.T / np.where(ok, a[:, None] * a[None], 1)
        s, d = g[same & ok], g[diff & ok]; out.append((s.mean() if len(s) else 0, d.mean() if len(d) else 0, len(s) // 2))
    return out
def reader_agreement(desc):
    out = []
    for q in QS:
        p = [(r[0][q].rstrip('?'), r[1][q].rstrip('?')) for r in desc.values() if len(r) == 2]; p = [(a, b) for a, b in p if a not in 'h' and b not in 'h']
        o = np.mean([a == b for a, b in p]) if p else 0; c = defaultdict(float)
        for a, b in p: c[a] += .5 / len(p); c[b] += .5 / len(p)
        e = sum(v * v for v in c.values()); out.append((o, (o - e) / (1 - e) if e < 1 else 0, len(p)))
    return out
if __name__ == '__main__':
    desc = load('readers/deck/[ab]-*.tsv'); D = Deck(desc); T = D.tensor(); ra = reader_agreement(desc); rl = reliability(D)
    print(len(D.ids), 'pictures', len(D.names), 'plants', sum(len(v) == 2 for v in desc.values()), 'described twice')
    for q, a, r in zip(QS, ra, rl): print(f'{q:9} readers agree {a[0]:.2f} kappa {a[1]:.2f} n {a[2]:3} | same plant {r[0]:.2f} other plants {r[1]:.2f} lift {(r[0]-r[1])/(1-r[1]+1e-9):+.2f} pairs {r[2]}')
    w = np.array([max(0, (s - d) / (1 - d + 1e-9)) for s, d, _ in rl]); w /= max(w.max(), 1e-9)
    S = (T * w).sum(2); ki = np.array([D.names.index(n) for n in D.name]); ok = ~np.isnan(S[np.arange(len(ki)), ki])
    rank = np.array([1 + (S[i] > S[i, ki[i]]).sum() for i in np.flatnonzero(ok)]); nc = np.array([(~np.isnan(S[i])).sum() for i in np.flatnonzero(ok)])
    print('ranked', len(rank), 'candidates about', int(np.median(nc)), '| first', (rank == 1).mean().round(3), 'top5', (rank <= 5).mean().round(3), 'top10', (rank <= 10).mean().round(3), 'top quarter', (rank <= nc / 4).mean().round(3), 'median rank', np.median(rank))

"""Fit of every claimed name to its MS 408 drawing, against the same measurement on labelled pictures (AMENDMENTS.md B1).
For drawing d only the questions both readers could answer are used. The deck is then scored with exactly those questions, so a leaf without root is compared with labelled pictures treated as if they too showed only that much.
Writes results/plant-fit.tsv and results/plant-top.tsv. Run only after the lock."""
import csv, sys
import numpy as np
from blindid import A, Deck, QI, QS, answered, load, matrix, reader_agreement
from calibrate import weights
from fit import fit_b, soft, true_index
from recall import recalled
def judge(D, X1, w, T, drop=(), group=None):
    """scores of one drawing for all names, plus how right names of labelled pictures do on the same questions"""
    a = answered(X1[None])[0] > 0; v = w * a; ki = true_index(D); S = (T * v).sum(2); ok = ~np.isnan(S[np.arange(len(ki)), ki]); ok = ok if group is None else ok & group; b = fit_b(S[ok], ki[ok])
    L, has = D.ratio(None, drop); s = np.array([(X1 * L[k] * v[QI]).sum() for k in range(len(D.names))]); s[has == 0] = np.nan; P = soft(s[None], b)[0]
    n = (~np.isnan(S)).sum(1); tr = np.array([(1 + np.nansum(S[i] > S[i, ki[i]])) / n[i] for i in np.flatnonzero(ok)]); Pd = soft(S[ok], b); top = Pd.max(1); hit = Pd.argmax(1) == ki[ok]
    return s, P, tr, top, hit, int(a.sum())
def main(pattern='readers/ms/[ab]-*.tsv'):
    dd = load('readers/deck/[ab]-*.tsv'); D = Deck(dd); ag = reader_agreement(dd); w = weights(D, None, ag); T = D.tensor(); ms = load(pattern); ids = sorted(ms); X = matrix(ms, ids); rec = recalled(dd, D.ids, [str(n) for n in D.name])
    num = {}; cited = set()
    for r in csv.DictReader(open(A / 'design/deck.tsv'), delimiter='\t'):
        num[int(r['name_no'])] = r['name']; cited |= {r['id']} if r['fresh'] == 'cited' else set()
    claims = [(r['id'], r['id'][4:], num.get(int(r['id'][1:3]))) for r in csv.DictReader(open(A / 'design/claims.tsv'), delimiter='\t') if r['type'] == 'P' and len(r['id']) == 8 and r['id'][1:3].isdigit()]
    by = {}
    for c, d, n in claims: by.setdefault(d, []).append((c, n))
    out, tops = [], []
    for i, d in enumerate(ids):
        said = [n for _, n in by.get(d, []) if n and recalled({d: ms[d]}, [d], [n])[0]]; s, P, tr, top, hit, nq = judge(D, X[i], w, T, (), rec if said else ~rec); order = np.argsort(-np.nan_to_num(s, nan=-1e9)); N = (~np.isnan(s)).sum(); near = np.abs(top - P.max()) <= max(.05, .25 * P.max())
        tops.append((d, nq, '; '.join(f'{D.names[k]} {P[k]:.2f}' for k in order[:5]), f'{hit[near].mean() if near.sum() >= 10 else hit.mean():.2f}', int(near.sum())))
        for c, n in by.get(d, []):
            if n is None or n not in D.names: out.append((c, d, n or 'no labelled picture', nq) + ('',) * 7); continue
            k = D.names.index(n); r = 1 + np.nansum(s > s[k]); fam = len(set(D.fam[D.name == n])); out.append((c, d, n, nq, int(r), int(N), f'{P[k]:.3f}', f'{(tr >= r / N).mean():.2f}', f'{(tr <= r / N).mean():.2f}', fam, 'yes' if n in said else 'no'))
    for f, h, R in (('plant-fit', 'claim drawing name questions rank of chance right_names_ranking_this_low_or_lower right_names_ranking_this_high_or_higher picture_families reader_thought_of_it', out), ('plant-top', 'drawing questions five_best_fitting_names best_name_right_on_labelled_pictures_with_similar_chance labelled_pictures', tops)):
        with open(A / f'results/{f}.tsv', 'w') as g: g.write('\t'.join(h.split()) + '\n' + ''.join('\t'.join(map(str, r)) + '\n' for r in R))
    return out, tops
if __name__ == '__main__': o, t = main(); print(len(o), 'claims', len(t), 'drawings')

"""Run with NumPy. Only write tables in this directory."""
import csv
import re
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'tools'))
from blindid import Deck, QI, SMOOTH, load, matrix, reader_agreement, reliability
from calibrate import SEED, weights
from fit import true_index


def table(path):
    with (HERE.parent / path).open() as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def save(file, header, rows):
    with (HERE / file).open('w') as f:
        writer = csv.writer(f, delimiter='\t', lineterminator='\n')
        writer.writerow(header.split())
        writer.writerows(rows)


GROUPS = {'blue': 'blue violet purple', 'red': 'red pink crimson',
          'orange': 'orange peach rust', 'yellow': 'yellow', 'green': 'green', 'brown': 'brown'}
HUE = {word: group for group, words in GROUPS.items() for word in words.split()}


def raw(row):
    return row['crootleaf'].split('/')[2]


def hues(row):
    if row['flower'] != 'y' or '?' in raw(row):
        return set()
    return {HUE[w] for w in re.findall('[a-z]+', raw(row).lower()) if w in HUE}


def votes(data, ids):
    result = []
    for key in ids:
        a, b = data[key]
        shared = hues(a) & hues(b)
        result.append([int(g in shared) / max(1, len(shared)) for g in GROUPS])
    return np.array(result)


def describe(v):
    return '+'.join(g for g, x in zip(GROUPS, v) if x)


def paint_weight(deck, colors, subset, agreement):
    # Same cross-family comparison and scale as calibrate.weights.
    valid = subset & (colors.sum(1) > 0)
    x, book, name = colors[valid], deck.fam[valid], deck.name[valid]
    pairs = np.triu(book[:, None] != book, 1)
    same = name[:, None] == name
    overlap = x @ x.T
    hits, other = overlap[pairs & same], overlap[pairs & ~same]
    if len(hits) < 20 or not len(other):
        return 0.
    scale = max((s-d)/(1-d+1e-9) for (s, d, n), a in zip(reliability(deck, subset), agreement)
                if n >= 20 and a[0] >= .6)
    lift = (hits.mean()-other.mean())/(1-other.mean()+1e-9)
    return min(.5, max(0., lift/scale))


def paint_ratio(deck, colors, without=None):
    # One mean per name and book family, as in blindid.Deck.ratio.
    counts = np.zeros((len(deck.names), len(GROUPS)))
    for k, name in enumerate(deck.names):
        for family in sorted(set(deck.fam[deck.name == name]) - {without}):
            counts[k] += colors[(deck.name == name) & (deck.fam == family)].mean(0)
    base = counts.sum(0) + .25
    base /= base.sum()
    return np.log((counts + SMOOTH * base) / (counts.sum(1, keepdims=True) + SMOOTH) / base), counts


def rank(s, k):
    return 1 + int((s > s[k]).sum())


def controls(deck, colors, agreement):
    T = deck.tensor()
    truth = true_index(deck)
    extra = np.zeros(T.shape[:2])
    for book in set(deck.fam):
        mask = deck.fam == book
        extra[mask] = colors[mask] @ paint_ratio(deck, colors, book)[0].T
    split = dict(zip(deck.names, np.random.default_rng(SEED).permutation(len(deck.names)) % 2))
    half = np.array([split[n] for n in deck.name])
    rows = []
    for test in (0, 1):
        train = half != test
        w = paint_weight(deck, colors, train, agreement)
        scores = (T * weights(deck, train, agreement)).sum(2)
        for i in np.flatnonzero(~train):
            k = truth[i]
            if np.isnan(scores[i, k]):
                continue
            rows.append([deck.ids[i], deck.fam[i], deck.name[i], test, describe(colors[i]),
                         round(w, 6), rank(scores[i], k), rank(scores[i] + w * extra[i], k)])
    save('controls.tsv', 'picture family name test_half paint weight original with_colour', rows)
    for h in (0, 1, None):
        sample = [r for r in rows if h is None or r[3] == h]
        print('half', h, 'n', len(sample), 'paint', sum(bool(r[4]) for r in sample), 'weight', sample[0][5])
        for cut in (1, 5):
            old, new = np.array([r[-2:] for r in sample]).T <= cut
            print('top', cut, old.sum(), new.sum(), 'gained', (~old & new).sum(), 'lost', (old & ~new).sum())

def assignments(deck, colors, agreement):
    ms = load('readers/ms/[ab]-*.tsv')
    W = weights(deck, None, agreement)
    L, _ = deck.ratio()
    w = paint_weight(deck, colors, np.ones(len(deck.ids), dtype=bool), agreement)
    paint, counts = paint_ratio(deck, colors)
    verdict = {r['id']: r['verdict'] for r in table('results/final.tsv')}
    claims = {r['id']: r for r in table('design/claims.tsv')}
    names = {r['no']: r['name'] for r in table('results/working-names.tsv')}
    rows = []
    for r in table('results/plant-fit.tsv'):
        key, d = r['claim'], r['drawing']
        a, b = ms[d]
        x = matrix(ms, [d])[0]
        s = np.array([(x * row * W[QI]).sum() for row in L])
        v = votes(ms, [d])[0]
        original = revised = refs = added = ''
        if r['rank']:
            k = deck.names.index(r['name'])
            original = rank(s, k)
            assert original == int(r['rank']), (key, original, r['rank'])
            refs = describe(counts[k])
            bonus = w * (paint @ v)
            revised = rank(s + bonus, k)
            added = round(bonus[k], 6)
        if not original:
            reason = 'no labelled picture'
        elif a['flower'] != 'y' or b['flower'] != 'y':
            reason = 'flower uncertain or absent'
        elif d.startswith('F'):
            reason = 'one grey view'
        elif not v.any():
            reason = 'no shared hue scored'
        elif not refs:
            reason = 'rivals only'
        else:
            reason = 'direct comparison'
        rows.append([key, d, claims[key]['subject'].split(' ', 1)[-1], names[str(int(key[1:3]))],
                     verdict[key], a['flower'], raw(a), b['flower'], raw(b), describe(v),
                     refs, reason, added, original, revised])
    assert len(rows) == 86
    save('assignments.tsv', 'id drawing folio working_name original_verdict flower_A paint_A flower_B paint_B agreed reference_hues comparison score_added original_rank with_colour', rows)
    print('full weight', w)


if __name__ == '__main__':
    data = load('readers/deck/[ab]-*.tsv')
    deck = Deck(data)
    colors = votes(data, deck.ids)
    agreement = reader_agreement(data)
    controls(deck, colors, agreement)
    assignments(deck, colors, agreement)


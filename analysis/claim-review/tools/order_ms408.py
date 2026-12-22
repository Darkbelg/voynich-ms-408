"""Do the claimed names of the large MS 408 drawings keep the entry order of a labelled herbal? Statistic and null of order_control.py, distance 1, 20,000 shuffles.
Two leaf orders: as bound now, and the two leaves of each bifolium as neighbours. Primary set: names not Weakened. A name whose cited picture comes from the tested book is left out.
Writes results/order.tsv"""
import csv, re, sys
from collections import defaultdict
from pathlib import Path
from order_control import seqs, pairs
from genera import latin, SYN
import random
A = Path(__file__).resolve().parents[1]; ROOT = A.parents[1]; N = 20000; rd = lambda p: list(csv.DictReader(open(p), delimiter='\t'))
V = {r['claim']: r for r in rd(A / 'results/plant-verdicts.tsv')}; deck = {int(r['name_no']): r['name'] for r in rd(A / 'design/deck.tsv')}
IDX = [r for r in rd(ROOT / 'analysis/herbal-index/voynich.tsv') if r['id'][0] == 'H']; C = {r['id']: r for r in rd(A / 'design/claims.tsv')}
gen = {}
for r in rd(ROOT / 'analysis/herbal-index/plants.tsv'):
    for g, e in latin(r['taxon']): gen.setdefault(g, 0)
def genera(claim):
    t = C[claim]['claim'] + ' ' + V[claim]['name']; g = {SYN.get(x, x) for x in re.findall(r'\b[A-Z][a-z]{3,}\b', t) if x in gen}; return g
NAME = {'Black henbane': 'Hyoscyamus', 'Deadly nightshade': 'Atropa', 'Vervain': 'Verbena', 'Pansy': 'Viola', 'Castor': 'Ricinus', 'Herb Paris': 'Paris', 'Water lily': 'Nymphaea', 'Poppy': 'Papaver', 'Daisy': 'Bellis', 'Knapweed or cornflower': 'Centaurea', 'Hemp': 'Cannabis', 'Borage': 'Borago', 'Cranesbill': 'Geranium', 'Lunaria': 'Botrychium', 'Dropwort': 'Filipendula', 'Nigella': 'Nigella', 'Rupturewort': 'Herniaria', 'Yarrow': 'Achillea', 'Black bryony': 'Dioscorea', 'Self-heal': 'Prunella', 'Speedwell': 'Veronica', 'Bistort': 'Bistorta', 'Plantain': 'Plantago', 'Campion': 'Silene', 'Lupin': 'Lupinus', 'Mercury': 'Mercurialis', 'Houseleek': 'Sempervivum', 'Thistle': 'Carduus', 'Dragon arum': 'Dracunculus', 'Eryngo': 'Eryngium', 'Spotted persicaria': 'Persicaria', 'Burnet': 'Sanguisorba', 'Bittercress': 'Cardamine', 'Burdock': 'Arctium', 'Elecampane': 'Inula', 'Pot marigold': 'Calendula', 'Ground ivy': 'Glechoma', 'Asarabacca': 'Asarum', 'Teasel': 'Dipsacus', 'Liquorice': 'Glycyrrhiza', 'Wood anemone': 'Anemone', 'Comfrey': 'Symphytum', 'Germander': 'Teucrium', 'Peony': 'Paeonia', 'Wormwood': 'Artemisia', 'Bugloss group': 'Echium'}
def sequence(ok, order): return [frozenset().union(*(ok.get(i, frozenset()) for i in [d])) for d in order]
def leaf(r): m = re.match(r'f(\d+)', r['folio']); return int(m[1])
now = [r['id'] for r in IDX]
quire = [(1, 8), (9, 16), (17, 24), (25, 32), (33, 40), (41, 48), (49, 56), (57, 66), (87, 90), (93, 96)]
def bif():
    out = []
    for a, b in quire:
        for k in range((b - a + 1) // 2):
            for f in (a + k, b - k): out += [r['id'] for r in IDX if leaf(r) == f]
    return out + [r['id'] for r in IDX if r['id'] not in out]
ALL = seqs(); rows = []
for label, use in (('names not Weakened', lambda v: v != 'Weakened'), ('all names', lambda v: True)):
    base = {}; cited = defaultdict(set)
    for c, r in V.items():
        if r['drawing'][0] == 'H' and use(r['verdict']):
            g = {NAME[r['name']]} if r['name'] in NAME else genera(c)
            base[r['drawing']] = frozenset(SYN.get(x, x) for x in g); cited[r['drawing']] = (C[c]['refs'] + ' ' + C[c]['evidence_used']).lower()
    for oname, order in (('as bound', now), ('bifolia', bif())):
        for b, seq in sorted(ALL.items()):
            key = {'marciana': 'marciana', 'pavia': 'pavia', 'florence': 'florence', 'm652': 'm.652', 'm873': 'm.873', 'nap': 'naples', 'well626': 'ms.626', 'rome': 'casanatense'}.get(b, b)
            ok = {d: g for d, g in base.items() if key not in cited[d]}; w = sequence(ok, order); pa = pairs(w); s = len(pa & pairs(seq)); idx = [i for i, x in enumerate(seq) if x]; r = random.Random(408); ge = 0; tot = 0
            pool = [seq[i] for i in idx]
            for _ in range(N if s else 0):
                v = pool[:]; r.shuffle(v); c = list(seq)
                for i, x in zip(idx, v): c[i] = x
                k = len(pa & pairs(c)); ge += k >= s; tot += k
            rows.append((label, oname, b, len(ok), sum(any(g & x for x in seq) for g in ok.values()), s, f'{tot/N:.2f}' if s else '', f'{(1+ge)/(N+1):.4f}' if s else '1'))
with open(A / 'results/order.tsv', 'w') as f: f.write('names\tleaf_order\tbook\tnames_used\tnames_in_book\tshared_neighbours\texpected_by_chance\tp\n' + ''.join('\t'.join(map(str, r)) + '\n' for r in rows))
for r in sorted(rows, key=lambda r: float(r[-1]))[:14]: print(r)
print(len(rows), 'tests; with p <= .0025:', sum(float(r[-1]) <= .0025 for r in rows))
base = {r['drawing']: frozenset({NAME[r['name']]} if r['name'] in NAME else genera(c)) for c, r in V.items() if r['drawing'][0] == 'H'}
print('named large drawings', len(base), 'without genus', [d for d, g in base.items() if not g], '| neighbour pairs with a name on both: as bound', len(pairs(sequence(base, now))), 'bifolia', len(pairs(sequence(base, bif()))))
import statistics
for b, seq in ALL.items():
    pa = pairs(sequence(base, now)); idx = [x for x in seq if x]; r = random.Random(5); k = []
    for _ in range(300): r.shuffle(idx); k.append(len(pa & pairs(idx)))
    print(b, len(idx), f'neighbour pairs expected by chance {statistics.mean(k):.2f}')

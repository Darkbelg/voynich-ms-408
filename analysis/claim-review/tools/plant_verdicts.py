"""Provisional verdicts for the plant names from the two picture tests, by the rule in verdict_rule.py. Writes results/plant-verdicts.tsv"""
import csv, json
from blindid import A
from score_trials import answers, key
from verdict_rule import verdict
F = {r['claim']: r for r in csv.DictReader(open(A / 'results/plant-fit.tsv'), delimiter='\t')}; K = {json.loads(k['meta'])['claim']: k for k in key('design/lineups-ms.tsv').values()}; R = answers('readers/trials/m[ab]-*.tsv'); out = []
for c, f in F.items():
    k = K.get(c)
    if not k:
        why = 'no labelled picture of this plant on disk' if not f['rank'] else 'only pictures the project already used for this claim'; out.append((c, f['drawing'], f['name'], f['rank'], f['chance'], f['right_names_ranking_this_low_or_lower'], '', '', '', '', 'Insufficient evidence', why)); continue
    rs = R[k['tid']]; L = k['claimed']; o = json.loads(k['meta'])['options']; pts = [int(r[L]) for r in rs]; best = [max(((int(r[x]), x) for x in 'ABCDEF' if x != L)) for r in rs]; name = lambda x: o[k['letters'].index(x)]; low = float(f['right_names_ranking_this_low_or_lower'])
    v = verdict(pts, [b[0] for b in best], [int(r['none']) for r in rs], int(f['rank']) / int(f['of']), low); fam = int(f['picture_families']); why = ''
    if v == 'Supported' and fam < 2: v, why = 'Still plausible', 'reaches the mark, but labelled pictures from one book family only'
    if v == 'Still plausible' and best[0][1] == best[1][1] and min(b[0] for b in best) >= 70 and all(b[0] > p for b, p in zip(best, pts)): v, why = 'Weakened', 'both readers prefer ' + name(best[0][1])
    out.append((c, f['drawing'], f['name'], f['rank'], f['chance'], f['right_names_ranking_this_low_or_lower'], '/'.join(map(str, pts)), '/'.join(f'{name(b[1])} {b[0]}' for b in best), '/'.join(r['none'] for r in rs), fam, v, why))
with open(A / 'results/plant-verdicts.tsv', 'w') as g: g.write('claim\tdrawing\tname\trank\tchance\tright_names_this_low\tpoints\tbest_other\tnone\tfamilies\tverdict\twhy\n' + ''.join('\t'.join(map(str, r)) + '\n' for r in out))
if __name__ == '__main__':
    import collections; print(collections.Counter(r[-2] for r in out))
    for r in sorted(out, key=lambda r: (r[-2], -sum(int(x) for x in r[6].split('/') if x) if r[6] else 0)): print(' | '.join(map(str, r)))

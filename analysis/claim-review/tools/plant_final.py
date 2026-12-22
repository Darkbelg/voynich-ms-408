"""Final verdicts for all plant names from the two picture tests plus the broken necessary features (AMENDMENTS B2, C2, C4). Writes results/plant-final.tsv"""
import csv, json, re
from blindid import A
from score_trials import answers, key
from verdict_rule import verdict
rd = lambda p: list(csv.DictReader(open(A / p), delimiter='\t', quoting=csv.QUOTE_NONE))
rows = []
nec = {}
for r in rd('results/plant-necessary.tsv'): nec.setdefault(r['claim'], []).append((r['feature'], r['allowed'], r['seen by the two readers'], r['contradicted there'], r['labelled pictures'], r['use']))
for r in rd('results/plant-verdicts.tsv'): rows.append(dict(claim=r['claim'], drawing=r['drawing'], name=r['name'], rank=r['rank'], low=r['right_names_this_low'], points=r['points'], best=r['best_other'], none=r['none'], fam=r['families'], v=r['verdict'], why=r['why']))
K = {json.loads(k['meta'])['claim']: k for k in key('design/lineups-b.tsv').values()}; R = answers('readers/trials/n[ab]-*.tsv')
for f in rd('results/plant-b.tsv'):
    d = dict(claim=f['claim'], drawing=f['drawing'], name=f['name'], rank=f['rank_by_coded_features'], low=f['right_names_ranking_this_low_or_lower'], points='', best='', none='', fam='', v='Insufficient evidence', why=f['name'] if 'no labelled' in f['name'] else 'only pictures the project already used for this claim' if f['rank_by_coded_features'] else 'no labelled picture of this plant on disk')
    for x in re.split(r' \|\| ', f['necessary_features_contradicted'] or ''):
        m = re.match(r'(\w+): needs (.*), both saw (.*) \((.*?); contradicted in (\d+) of (\d+)', x)
        if m: nec.setdefault(f['claim'], []).append((m[1], m[2], m[3], m[5], m[6], m[4]))
    k = K.get(f['claim'])
    if k:
        rs = R[k['tid']]; L = k['claimed']; o = json.loads(k['meta'])['options']; pts = [int(r[L]) for r in rs]; best = [max(((int(r[x]), x) for x in 'ABCDEF' if x != L)) for r in rs]; name = lambda x: o[k['letters'].index(x)]
        d['v'] = verdict(pts, [b[0] for b in best], [int(r['none']) for r in rs], int(d['rank']) / int(f['of']), float(d['low'])); d['why'] = ''; d['points'] = '/'.join(map(str, pts)); d['best'] = '/'.join(f'{name(b[1])} {b[0]}' for b in best); d['none'] = '/'.join(r['none'] for r in rs)
        if best[0][1] == best[1][1] and min(b[0] for b in best) >= 70: d['v'], d['why'] = 'Weakened', 'both readers prefer ' + name(best[0][1])
    rows.append(d)
for d in rows:
    n = nec.get(d['claim'], []); hard = [x for x in n if x[5] == 'may rule out']; soft = [x for x in n if x[5] != 'may rule out']; t = lambda x: f'{x[0]}: {x[1]} expected, {x[2]} seen, broken in {x[3]} of {x[4]} labelled pictures'
    d['hard'] = ' || '.join(map(t, hard)); d['soft'] = ' || '.join(map(t, soft)); low = d['points'] and max(map(int, d['points'].split('/'))) <= 5; d['candidate'] = 'yes' if hard and low else ''
    if hard and d['v'] in ('Still plausible', 'Insufficient evidence', 'Supported'): d['v'] = 'Weakened'; d['why'] = (d['why'] + '; ' if d['why'] else '') + 'a feature that every labelled picture has is drawn differently'
H = 'claim drawing name rank low points best none fam v why hard soft candidate'.split()
open(A / 'results/plant-final.tsv', 'w').write('\t'.join('claim drawing name rank_by_features right_names_this_low points best_other none families verdict why broken_features_that_may_exclude other_broken_features candidate_for_exclusion'.split()) + '\n' + ''.join('\t'.join(str(d[h]) for h in H) + '\n' for d in rows))
if __name__ == '__main__':
    import collections; print(len(rows), collections.Counter(d['v'] for d in rows)); 
    for d in rows:
        if d['v'] in ('Supported', 'Weakened') or d['candidate'] or d['claim'].startswith('P-') and d['points'] and max(map(int, d['points'].split('/'))) >= 25: print(' | '.join(str(d[h]) for h in H)[:420])

"""Puts the verdict of every claim together. Writes results/final.tsv and results/judge-differences.tsv.
Order: results/overrides.tsv (coordinator after seeing the evidence, with reason) > scripts for plants, pairs, names > the two judges > tier C."""
import csv, glob, re, collections
from pathlib import Path
A = Path(__file__).resolve().parents[1]; rd = lambda p: list(csv.DictReader(open(A / p), delimiter='\t', quoting=csv.QUOTE_NONE)) if (A / p).exists() else []
C = {r['id']: r for r in rd('design/claims.tsv')}; H = 'id verdict why confidence prediction observations counterexample change missing narrower correction kind places decided_by'.split(); F = {}
DR = {r['id']: r for r in csv.DictReader(open(A.parents[1] / 'analysis/herbal-index/voynich.tsv'), delimiter='\t')}
def place(d): return f'scan {DR[d]["scan"]} box {DR[d]["box"]} (f. {DR[d]["folio"].lstrip("f")}, {d})'
ORDER = ['Insufficient evidence', 'Still plausible', 'Weakened', 'Supported', 'Ruled out']  # used only for the note
# judges
J = collections.defaultdict(dict)
for p in sorted(glob.glob(str(A / 'judges/*.tsv'))):
    for r in rd(Path(p).relative_to(A)): J[r['id']][Path(p).name[0]] = r
def less(a, b):
    s = {a, b}
    if 'Not tested' in s: return (s - {'Not tested'}).pop() if len(s) > 1 else 'Not tested'
    if s == {'Ruled out', 'Weakened'}: return 'Weakened'
    if s == {'Supported', 'Still plausible'}: return 'Still plausible'
    if 'Insufficient evidence' in s and 'Still plausible' in s: return 'Insufficient evidence'
    if s & {'Supported'} and s & {'Weakened', 'Ruled out'}: return 'Still plausible'
    if s == {'Still plausible', 'Weakened'}: return 'Still plausible'
    return 'Insufficient evidence'
diff = []
for i, d in J.items():
    if len(d) < 2: continue
    a, b = d['a'], d['b']
    if a['verdict'] == b['verdict']:
        lo = min((a, b), key=lambda r: ['low', 'medium', 'high'].index(r['confidence'])); m = dict(a, confidence=lo['confidence']); m['decided_by'] = 'two judges, same verdict'
        if b['counterexample'] != '-' and len(b['counterexample']) > len(a['counterexample']): m['counterexample'] = b['counterexample']
        for c in ('narrower', 'correction', 'missing'):
            if m[c] == '-' and b[c] != '-': m[c] = b[c]
    else:
        v = less(a['verdict'], b['verdict']); src = a if a['verdict'] == v else b if b['verdict'] == v else a; m = dict(src, verdict=v, confidence='low'); m['decided_by'] = f'two judges differ ({a["verdict"]} / {b["verdict"]}); the less definite verdict stands'; m['why'] = src['why'] if src['verdict'] == v else f'One judge: {a["why"]} Other judge: {b["why"]}'
        diff.append((i, C[i]['claim'], a['verdict'], a['why'], b['verdict'], b['why'], v))
    F[i] = m
with open(A / 'results/judge-differences.tsv', 'w') as f: f.write('id\tclaim\ta\twhy_a\tb\twhy_b\ttaken\n' + ''.join('\t'.join(r) + '\n' for r in diff))
# plants
for r in rd('results/plant-final.tsv'):
    i, d, n = r['claim'], r['drawing'], r['name']; v = r['verdict']; pts, none = r['points'].replace('/', ' and '), r['none'].replace('/', ' and '); hard, soft = r['broken_features_that_may_exclude'], r['other_broken_features']; obs = []
    if pts: obs.append(f'Both blind readers judged a line-up of six labelled medieval plants: the claimed plant got {pts} of 100 points, "none of these" {none}, the best other plant {r["best_other"].replace("/", " and ")}.')
    if r['rank_by_features']: obs.append(f'By the coded features of the drawing the name ranks {r["rank_by_features"]} of 138; {round(100 * float(r["right_names_this_low"]))} % of right names on labelled pictures rank this low or lower.')
    if hard: obs.append('Drawn differently from every labelled picture, for both describers: ' + hard + '.')
    if soft: obs.append('Also differs, but labelled pictures differ too or are too few: ' + soft + '.')
    p = [int(x) for x in r['points'].split('/')] if r['points'] else []
    why = {'Supported': 'Both readers find the plant among six and in its own right, and nothing it needs is contradicted.', 'Weakened': (r['why'][:1].upper() + r['why'][1:] + '.') if r['why'] else 'Both readers gave it five points or fewer and its coded features rank it as low as only one right name in ten.', 'Still plausible': 'Nothing excludes it, but it is no better supported than a good-looking wrong name would be.', 'Insufficient evidence': r['why'][:1].upper() + r['why'][1:] + '.'}[v]
    if v == 'Still plausible' and p and min(p) >= 40: why = 'It is the best of the six plants for both readers, but below the mark of 70 points that wrong names almost never reach' + ('.' if all(x > int(y) + 5 for x, y in zip(p, none.split(' and '))) else ', and "none of these" scored about as high or higher.')
    F[i] = dict(id=i, verdict=v, why=why, confidence={'Supported': 'medium', 'Weakened': 'medium' if p and max(p) <= 5 else 'low', 'Still plausible': 'medium', 'Insufficient evidence': 'medium'}[v], prediction=f'If the drawing shows {n if "labelled" not in n else "this plant"}, readers who do not know the name should pick its labelled pictures out of six and prefer them to "none", and its fixed features should not be contradicted.', observations=' '.join(obs) or 'No comparison was possible.', counterexample={'Supported': 'A round slotted leaf also occurs on other water and marsh plants.', 'Weakened': 'Right names fail such a test too: one labelled picture in ten breaks a feature that all others of its plant share, and one right name in eleven scores this low.', 'Still plausible': f'"None of these" got {none} points.' if none else '-', 'Insufficient evidence': '-'}[v], change='A labelled picture made before about 1450 that repeats this drawing in root, leaf and flower together would raise it; a labelled picture of another plant that does so would weaken it.', missing=('A labelled medieval picture of this plant that the project has not used yet.' if v == 'Insufficient evidence' else 'A labelled picture that shares the drawing\'s least ordinary part, usually its root.'), narrower='-', correction='-', kind='new', places=place(d), decided_by='locked rule for plant names')
# pairs
rule = collections.defaultdict(list)
for r in rd('results/pair-verdicts.tsv'): rule[r['claim']].append(r)
for i, L in rule.items():
    if i not in C or (i in J and len(J[i]) == 2): continue
    t = C[i]['type']; S = [r for r in L]; txt = []; ps = []
    for r in S:
        txt.append(f'{r["a"] if r["a"][0] in "HFV" else "the MS 408 detail"} against {r["b"] if r["b"][0] in "HFV" else "its counterpart"}: {r["points"].replace("/", " and ")} of 100 points, best other panel {re.sub("[A-F]", "", r["best_other"]).replace("/", " and ")}, "none" {r["none"].replace("/", " and ")}' + (', named as copied by both readers' if r['model'] == 'copied for both' else ', named as copied by one reader' if r['model'] == 'copied for one' else ''))
        for x in (r['a'], r['b']):
            if x in DR: ps.append(place(x))
            elif x.startswith('analysis/'): ps.append(x)
    pl = [r['plant'] for r in S]; cop = all(r['model'] == 'copied for both' for r in S); need = t in 'KS'
    if need: v = 'Supported' if cop else 'Weakened' if all(x == 'miss' or x == 'Weakened' for x in pl) else 'Insufficient evidence'
    else: v = 'Supported' if all(x == 'Supported' for x in pl) else 'Weakened' if 'Weakened' in pl else 'Insufficient evidence'
    why = {'Supported': 'Both readers picked the counterpart out of six pictures' + (' and named particulars that point to copying.' if cop else '.'), 'Weakened': 'Both readers gave the counterpart five points or fewer' + (' and both preferred the same other drawing.' if 'Weakened' in pl else '.'), 'Insufficient evidence': ('It leads the line-up, but neither both readers nor enough particulars point to copying; likeness alone is not a shared model.' if need and any(x == 'Supported' for x in pl) else 'The readers did not find the pair; half of the known true pairs are missed in the same way, so a miss decides nothing.')}[v]
    F[i] = dict(id=i, verdict=v, why=why, confidence='high' if v == 'Supported' and cop else 'medium' if v != 'Insufficient evidence' else 'medium', prediction='If the two pictures ' + ('go back to one model, blind readers should pick the counterpart and name shared particulars that ordinary likeness does not explain.' if need else 'show one plant, blind readers should pick the counterpart out of six.'), observations='; '.join(txt) + '.', counterexample=' / '.join(x for x in S[0]['reason'].split(' || '))[:400] or '-', change='A second, unlike part that agrees or clearly disagrees at original size.', missing='A part of the plant that only one of the two drawings shows now, such as the flower or the root.' if t == 'R' else 'An intermediate copy that shares the particulars.', narrower='-', correction='-', kind='new', places=' ; '.join(dict.fromkeys(ps)) or '-', decided_by='locked rule for picture pairs')
# names, tier A
NW = collections.defaultdict(dict)
for p in glob.glob(str(A / 'results/names/*.tsv')):
    for r in rd(Path(p).relative_to(A)): NW[r['id']][Path(p).name[0]] = r
for r in rd('results/names-final.tsv'):
    a, b = NW[r['id']]['a'], NW[r['id']]['b']; s = a if a['verdict'] == r['verdict'] else b
    F[r['id']] = dict(id=r['id'], verdict=r['verdict'], why=(r['note'][:1].upper() + r['note'][1:] + '.') if r['note'] != '-' else {'Ruled out': 'Independent sources held here give different plants for the name.', 'Supported': 'Independent sources agree and none was found that differs.', 'Weakened': 'At least one good source speaks against it.', 'Still plausible': 'Too few independent witnesses to decide.'}[r['verdict']], confidence=min((a['confidence'].split()[0], b['confidence'].split()[0]), key=['low', 'medium', 'high'].index), prediction='If the name means one plant, independent editors and period descriptions should give that plant and no other.', observations=s['witnesses'].strip('"').replace('""', '"')[:1500], counterexample=s['strongest_counterexample'], change=s['what_would_change_it'], missing=s['missing'], narrower='-', correction='-', kind='new', places=' ; '.join(x.strip() for x in re.split(r' \|\| |; | \| ', s['pages_opened']) if x.strip().startswith('analysis/'))[:1500] or '-', decided_by='two workers on the page images')
# overrides
for r in rd('results/overrides.tsv'):
    if r['id'] not in F: F[r['id']] = {h: '-' for h in H}; F[r['id']]['id'] = r['id']
    for h in H:
        if h != 'id' and (r.get(h) or '-') != '-': F[r['id']][h] = r[h]
# the rest
for i, c in C.items():
    if i in F: continue
    F[i] = {h: '-' for h in H}; F[i].update(id=i, verdict='Not tested' if c['tier'] == 'C' else 'OPEN', why=c['tier_reason'] or '-', confidence='-', kind='record', decided_by='sorted out before testing, with the reason given' if c['tier'] == 'C' else 'OPEN')
# whole-page boxes that run past the edge of the scan stop at the edge
IX = {int(r['order']): (int(r['width']), int(r['height'])) for r in csv.DictReader(open(A.parents[1] / 'index.csv'))}
def clamp(m):
    w, h = IX[int(m[1])]; b = [float(x) for x in m.groups()[1:]]
    return m[0] if b[2] <= w and b[3] <= h else f'scan {m[1]} box {b[0]:g},{b[1]:g},{min(b[2], w):g},{min(b[3], h):g}'
for i in C: F[i]['places'] = re.sub(r'scan (\d+) box ([\d.]+),([\d.]+),([\d.]+),([\d.]+\d|\d+)', clamp, F[i].get('places') or '-')
with open(A / 'results/final.tsv', 'w') as f: f.write('\t'.join(H) + '\n' + ''.join('\t'.join(re.sub(r'[\t\n\r]+', ' ', str(F[i].get(h) or '-')) for h in H) + '\n' for i in C))
with open(A / 'results/corrections.tsv', 'w') as f: f.write('id\tverdict\tclaim\tcorrection\n' + ''.join('\t'.join(re.sub(r'[\t\n\r]+', ' ', x) for x in (i, F[i]['verdict'], C[i]['claim'], F[i]['correction'])) + '\n' for i in C if (F[i].get('correction') or '-') != '-'))
if __name__ == '__main__':
    n = collections.Counter((C[i]['type'], F[i]['verdict']) for i in C); print(collections.Counter(F[i]['verdict'] for i in C)); print('judge differences', len(diff), collections.Counter((min(d[2], d[4]), max(d[2], d[4])) for d in diff).most_common())

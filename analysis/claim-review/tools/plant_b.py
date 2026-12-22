"""Tier B plant claims: rank of the claimed name by coded features and contradicted necessary features. They had no picture line-up, so nothing here can support a name. Writes results/plant-b.tsv"""
import csv
import numpy as np
from blindid import A, Deck, load, matrix, reader_agreement
from calibrate import weights
from ms_fit import judge
from necessary import base, necessary
MAP = dict(H006='Hypericum', H008='Herb Paris', H027='Herb Paris', H033='Knapweed or cornflower', H039="|jacob's ladder", H042='Cranesbill', H044='Campion', H045='Campion', H050='Convallaria', H052='Sambucus', H058='Mercury', H063='Campion', H068='Oak', H069='Cranesbill', H071='Valeriana', H074='|artichoke or cardoon', H082='Arum', H083='Sorrel', H092='Solomon’s seal', H097='Chelidonium', H099='Cyclamen', H102='Mandragora', H109='Comfrey', H110='Columbine', H111='Gentiana', H117='Vicia', H129='Comfrey', H133='Aconitum', H134='Smilax', F011='Umbilicus', F054='Ranunculus|creeping buttercup', F104='Tuberous orchid', F119='Arum', F120='Wild strawberry', F127='Alchemilla', F130='Nettle', F132='Daisy', F144='Maidenhair fern', F148='Borage', F152='Cichorium', F154='Polygonum', F161='Daisy', F167='Poppy', F177='Water lily', F183='Poppy', F184='Mandragora', F201='Solomon’s seal', F206='Borage', F238='Asphodelus')
del MAP['F011']  # marsh pennywort has no labelled picture; Umbilicus is its rival
del MAP['H083']  # the deck's sorrel is Rumex, not wood sorrel
# H107 is sneezewort, whose leaves are undivided; the deck's yarrow is Achillea millefolium, so it is left out
dd = load('readers/deck/[ab]-*.tsv'); D = Deck(dd); w = weights(D, None, reader_agreement(dd)); T = D.tensor(); ms = load('readers/ms/[ab]-*.tsv'); ids = sorted(ms); X = matrix(ms, ids); N = necessary()
use = {(r['plant'], r['column']): r for r in csv.DictReader(open(A / 'design/necessary.tsv'), delimiter='\t')}; cl = {}
for r in csv.DictReader(open(A / 'design/claims.tsv'), delimiter='\t', quoting=csv.QUOTE_NONE):
    if r['type'] == 'P' and r['tier'] == 'B': cl[r['id']] = 'F184' if r['id'] == 'P-X31' else r['id'][2:]
out = []
for c, d in cl.items():
    m = MAP.get(d)
    if d not in ids: continue
    if not m: out.append((c, d, 'no labelled picture of this plant') + ('',) * 6); continue
    n, _, prof = m.partition('|'); prof = prof or base(n); s, P, tr, top, hit, nq = judge(D, X[ids.index(d)], w, T); r = ('', '', '', '')
    if n in D.names: k = D.names.index(n); R = 1 + np.nansum(s > s[k]); M = (~np.isnan(s)).sum(); r = (int(R), int(M), f'{P[k]:.3f}', f'{(tr >= R / M).mean():.2f}')
    bad = []
    for (p, q), ok in N.items():
        if p != prof: continue
        v = [x[q] for x in ms[d]]; z = [x.rstrip('?') for x in v]
        if any(x in 'hx' for x in z) or any(x in ok for x in z): continue
        u = use[p, q]; bad.append(f'{q}: needs {" or ".join(sorted(ok))}, both saw {"/".join(v)} ({u["use"] if int(u["pictures"]) else "no labelled picture"}; contradicted in {u["contradicted"]} of {u["pictures"]} labelled pictures)')
    out.append((c, d, n or prof, nq) + r + (' || '.join(bad),))
with open(A / 'results/plant-b.tsv', 'w') as f: f.write('claim\tdrawing\tname\tquestions\trank_by_coded_features\tof\tchance\tright_names_ranking_this_low_or_lower\tnecessary_features_contradicted\n' + ''.join('\t'.join(map(str, r)) + '\n' for r in out))
for r in out: print(' | '.join(map(str, r))[:330])

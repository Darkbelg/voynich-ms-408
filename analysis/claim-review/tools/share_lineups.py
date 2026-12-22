"""The 73 claimed names as a set in the line-ups, against right names and best-looking wrong names in the controls."""
import json, math
from score_trials import answers, key, summary
def rates(pat, f, t): 
    R = answers(pat); K = key(f); S = [summary(R[i], k['claimed']) for i, k in K.items() if k['truth'] == t and len(R[i]) == 2]; return len(S), sum(s[1] for s in S), sum(s[2] for s in S)
T, F, M = rates('readers/trials/c[ab]-*.tsv', 'design/lineups-deck.tsv', 'T'), rates('readers/trials/c[ab]-*.tsv', 'design/lineups-deck.tsv', 'F'), rates('readers/trials/m[ab]-*.tsv', 'design/lineups-ms.tsv', '?')
for n, x in (('right names, labelled pictures', T), ('best-looking wrong names, labelled pictures', F), ('claimed names, MS 408', M)): print(f'{n}: {x[0]} | first of six for both readers {x[1]} ({x[1]/x[0]:.0%}) | also above "none" for both {x[2]} ({x[2]/x[0]:.0%})')
import random; rng = random.Random(1)
for i, n in ((1, 'first of six'), (2, 'also above none')):
    g = []
    for _ in range(40000):
        a, b = rng.betavariate(T[i] + .5, T[0] - T[i] + .5), rng.betavariate(F[i] + .5, F[0] - F[i] + .5); s = rng.random(); p = s * a + (1 - s) * b; g.append((s, M[i] * math.log(p) + (M[0] - M[i]) * math.log(1 - p)))
    m = max(w for _, w in g); g = sorted((s, math.exp(w - m)) for s, w in g); tot = sum(w for _, w in g); c = 0; q = {}
    for s, w in g:
        c += w / tot
        for z in (.05, .5, .95):
            if c >= z and z not in q: q[z] = s
    print(f'share of right names that fits "{n}": middle {q[.5]:.2f}, 90 % range {q[.05]:.2f} to {q[.95]:.2f}')

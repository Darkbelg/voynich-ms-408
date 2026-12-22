"""The rule for plant names, and what it does to names whose truth is known (deck controls). Fixed before the lock.
passes(...) returns Supported / Weakened / Still plausible from picture evidence alone; exclusion by a drawn feature is separate."""
import json
import numpy as np
SUP, LOW, TOP, REACH = 70, 5, .10, .10
def verdict(points, others, none, share_rank, low_right):
    """points: both readers' points for the claimed panel; others: per reader the best rival panel; none: per reader; share_rank: rank/names on the coded sheet; low_right: share of right names that rank this low or lower"""
    first = all(p > o and p > n for p, o, n in zip(points, others, none))
    if first and min(points) >= SUP and share_rank <= TOP: return 'Supported'
    if max(points) <= LOW and low_right <= REACH: return 'Weakened'
    return 'Still plausible'
if __name__ == '__main__':
    from blindid import Deck, load, reader_agreement
    from fit import crossfit
    from score_trials import answers, key
    desc = load('readers/deck/[ab]-*.tsv'); D = Deck(desc); S, P, ki, B = crossfit(D, D.tensor(), reader_agreement(desc)); n = (~np.isnan(S)).sum(1); ok = ~np.isnan(S[np.arange(len(ki)), ki]); tr = np.array([(1 + np.nansum(S[i] > S[i, ki[i]])) / n[i] for i in np.flatnonzero(ok)])
    R = answers('readers/trials/c[ab]-*.tsv'); K = key('design/lineups-deck.tsv'); out = {}
    for t, k in K.items():
        i = D.ids.index(json.loads(k['meta'])['picture']); names = json.loads(k['meta'])['options']
        for j, nm in enumerate(names):
            L = k['letters'][j]; q = D.names.index(nm); sr = (1 + np.nansum(S[i] > S[i, q])) / n[i]; low = (tr >= sr).mean(); rs = R[t]
            v = verdict([int(r[L]) for r in rs], [max(int(r[x]) for x in 'ABCDEF' if x != L) for r in rs], [int(r['none']) for r in rs], sr, low)
            c = 'right name' if nm == D.name[i] else ('wrong name that fits best' if j == 0 else 'other wrong name shown'); out.setdefault(c, []).append(v)
    for c, v in out.items(): print(f'{c}: {len(v)} |', {x: f'{v.count(x)} ({v.count(x)/len(v):.0%})' for x in ('Supported', 'Still plausible', 'Weakened')})
    # low scores without a line-up
    print('right names in the lowest tenth of the coded fit:', f'{(tr >= np.quantile(tr, .9)).mean():.2f}', 'rank share there', f'{np.quantile(tr, .9):.2f}')

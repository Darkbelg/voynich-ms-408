"""Look up possible completions and score the same masks on already assigned sites."""
from collections import Counter, defaultdict
from itertools import groupby
from pathlib import Path
import sys

OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(OUT.parents[1]))
from evidence.model import book, rows, PARTS, HERE, table, write
from evidence.flanks.test import split, name
from evidence.distances.find import gap, ROOT

PATTERNS = [tuple((g,) for g in (1, 87, 3) + (296,)*n + (64, 75)) for n in range(5)]


def segments(pages):
    for scan, rr in rows(pages).items():
        if scan in PARTS | {129, 130}:
            continue
        p = pages[scan-1]
        for r in rr:
            if r.kind != 'line' or r.bad or r.n in p.get('detachedRows', []):
                continue
            for _, sites in groupby(r.sites, key=lambda a: a.seg):
                yield r, list(sites)


def masks(w):
    # All sites, including competing assignments, may be the hidden site.
    for i, a in enumerate(w):
        if a.codes != (1,) and (i+1 == len(w) or w[i+1].codes != (87,)):
            continue
        for n, pattern in enumerate(PATTERNS):
            j = i + len(pattern)
            if j > len(w):
                break
            different = [k for k, g in enumerate(pattern, i) if g != w[k].codes]
            if len(different) <= 1:
                for k in different or range(i, j):
                    yield i, j, k, n


def tag(codes):
    return '+'.join(f'G{g}' for g in codes)


def full(a):
    return '+'.join(f'[{m[2] or m[1]}]' if m[4] else m[2] or m[1] for m in a.ms)


def distribution(c):
    return ' '.join(f'{tag(g)}={v}' for g, v in c.most_common())


def space(d):
    return 0 if d <= 6 else 1 if d < 20 else 2


def local(w, k):
    if k and k+1 < len(w) and w[k-1].codes and w[k+1].codes:
        adj = (w[k-1].codes, w[k+1].codes)
        return adj, (adj, space(gap(w[k-1], w[k])), space(gap(w[k], w[k+1])))
    return None, None


def flank(w, i, j, d):
    if i < d or j+d > len(w):
        return None
    extra = w[i-d:i] + w[j:j+d]
    if all(t.codes for t in extra):
        return tuple(t.codes for t in extra)


def count_by_key(segs):
    found, totals = [], defaultdict(Counter)
    for r, w in segs:
        f = split(r.s)
        for k, a in enumerate(w):
            if f > 0 and a.codes:
                for method, context in zip(('pair', 'intervals'), local(w, k)):
                    if context:
                        totals[method, context, f][a.codes] += 1
        for i, j, k, n in masks(w):
            a = w[k]
            key = n, k-i+1
            near, bins = local(w, k)
            keys = {'frame':key, 'pair':near, 'intervals':bins}
            if near:
                keys.update(frame_pair=(key, near), frame_intervals=(key, bins))
            for d in (1, 2, 3):
                extra = flank(w, i, j, d)
                if extra:
                    keys[f'plus{d}'] = (key, extra)
            if f > 0 and a.codes:
                for method, context in keys.items():
                    if method not in ('pair', 'intervals'):
                        totals[method, context, f][a.codes] += 1
            found.append((r, w, i, j, k, keys))
    return found, totals


def predict(totals, f, method, key):
    counts = Counter()
    if key:
        for train in range(1, 7):
            if train != f:
                counts.update(totals.get((method, key, train), {}))
    return counts


def recorded(r, w, i, j, k, keys):
    n, position = keys['frame']
    a = w[k]
    return dict(sample=name(split(r.s)), scan=r.s, row=r.n, cups=n, position=position,
                start=w[i].ink, end=w[j-1].ink, ink=a.ink, box=' '.join(map(str, a.box)),
                template=tag(PATTERNS[n][position-1]), recorded=full(a),
                before=gap(w[k-1], a) if k else '', after=gap(a, w[k+1]) if k+1 < len(w) else '',
                left=' '.join(map(full, w[max(0, i-3):i])), window=' '.join(map(full, w[i:j])),
                right=' '.join(map(full, w[j:j+3])))


def previous():
    old = defaultdict(list)
    for file in ('cupend/observations', 'cupend/parallel-observations', 'cupend/probe-answers',
                 'flanks/observations', 'sameend/open'):
        for t in table(HERE/(file+'.tsv')):
            old[int(t.get('ink', t.get('mask')))].append(' '.join([file, t.get('first',''), t.get('second','')]).strip())
    return old


def open_cases(pages, found, totals):
    notes = {int(t['ink']):t['note'] for t in table(ROOT/'analysis/parallel/review/open.tsv')}
    old = previous()
    for r, w, i, j, k, keys in found:
        a = w[k]
        if a.codes:
            continue
        p = pages[r.s-1]
        info = recorded(r, w, i, j, k, keys)
        info.update(folio=p['label'], local=str(ROOT/p['source']), yale=p['yale'],
                    existing=notes.get(a.ink, ''), earlier=' | '.join(old[a.ink]))
        # Descriptive comparisons include reserves. Keep them separate from predictions.
        for method in ('frame', 'frame_pair', 'frame_intervals', 'plus1', 'plus2', 'plus3'):
            if method in keys:
                matches = [(s.s, v[z]) for s, v, _, _, z, other in found
                           if s.s != r.s and v[z].codes and other.get(method) == keys[method]]
                info[method] = distribution(Counter(t.codes for _, t in matches))
                info[method+'_scans'] = len(set(x for x, _ in matches))
            else:
                info[method] = info[method+'_scans'] = ''
        for method in ('frame', 'pair', 'intervals', 'frame_pair', 'frame_intervals', 'plus1', 'plus2', 'plus3'):
            c = predict(totals, split(r.s), method, keys.get(method))
            info['train_'+method] = distribution(c)
        yield info


def hit(c, truth):
    highest = max(c.values())
    return (c[truth] == highest) / sum(n == highest for n in c.values())


def score(found, totals, eligible):
    accum = defaultdict(list)
    preferred = {}
    for r, w, i, j, k, keys in found:
        # If several masks hit one location, keep the longest then leftmost.
        ink = w[k].ink
        preferred[ink] = max(preferred.get(ink, (0, 0)), (j-i, -i))
    for r, w, i, j, k, keys in found:
        if not w[k].codes:
            continue
        f = split(r.s)
        truth = w[k].codes
        preds = {m:predict(totals, f, m, key) for m, key in keys.items() if key}
        for method, base in [('frame', 'pair'), ('frame_pair', 'pair'), ('frame_intervals','intervals'),
                             ('plus1','frame_pair'), ('plus2','frame_pair'), ('plus3','frame_pair')]:
            c, b = preds.get(method), preds.get(base)
            if not c or not b:
                continue
            labels = ['any', '%s/%s' % keys['frame']]
            if preferred[w[k].ink] == (j-i, -i):
                labels.append('unique')
            if keys['frame'] in eligible:
                labels.append('open_classes')
            for label in labels:
                accum[name(f), label, method, base].append((r.s, hit(c, truth), hit(b, truth)))
    for (sample, label, method, base), values in sorted(accum.items()):
        diffs = defaultdict(list)
        for s, a, b in values:
            diffs[s].append(a-b)
        yield dict(sample=sample, cups_position=label, method=method, comparison=base, n=len(values),
                   scans=len(diffs), hits=round(sum(a for _, a, _ in values), 3),
                   baseline=round(sum(b for _, _, b in values), 3),
                   better=sum(a > b for _, a, b in values), worse=sum(a < b for _, a, b in values),
                   mean_scan_gain=round(sum(sum(d)/len(d) for d in diffs.values())/len(diffs), 5))


def lower_edges(segs):
    """Two-way diagnostic. Neither the box nor these readings are independent of indexing."""
    for r, w in segs:
        for k in range(1, len(w)):
            left, a = w[k-1:k+1]
            if left.codes != (64,) or a.codes not in ((57,), (75,), ()):
                continue
            n = next((n for n in (1, 2) if k >= len(PATTERNS[n])-1 and
                      tuple(x.codes for x in w[k-len(PATTERNS[n])+1:k]) == PATTERNS[n][:-1]), '')
            right = w[k+1] if k+1 < len(w) else None
            yield dict(sample=name(split(r.s)), scan=r.s, row=r.n, cups=n, loop=left.ink,
                       loop_box=' '.join(map(str, left.box)), ink=a.ink, recorded=full(a),
                       box=' '.join(map(str, a.box)), lower=a.box[3]-left.box[3],
                       before=gap(left, a), after=gap(a, right) if right else '',
                       following=full(right) if right else '', next_ink=right.ink if right else '')


def main():
    pages = book()
    segs = list(segments(pages))
    found, totals = count_by_key(segs)
    targets = list(open_cases(pages, found, totals))
    eligible = {(t['cups'], t['position']) for t in targets}
    cases = [recorded(*a) for a in found]
    print('All masks', len(cases), 'unique targets',
          len(set(t['ink'] for t in cases)), 'open', len(targets))
    print('Exact matches', Counter(k['frame'][0] for _, w, i, j, z, k in found
                                  if z == i and w[z].codes == (1,)))
    write(OUT/'targets.tsv', targets)
    write(OUT/'masks.tsv', cases)
    write(OUT/'scores.tsv', list(score(found, totals, eligible)))
    lower = list(lower_edges(segs))
    write(OUT/'lower.tsv', lower)
    for g in ('G75', 'G57'):
        selected = [z for z in lower if z['recorded'] == g and z['cups']]
        outside = [z for z in lower if z['recorded'] == g and not z['cups']
                   and z['following'] == 'G1' and z['before'] <= 6 and z['after'] >= 20]
        print(g, len(selected), min(z['lower'] for z in selected), max(z['lower'] for z in selected),
              'other close-wide before G1', len(outside), [z['ink'] for z in outside if z['lower'] <= 0])


if __name__ == '__main__':
    main()

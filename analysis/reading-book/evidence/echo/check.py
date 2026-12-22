"""Return tests on short, uninterrupted passages in the reading book."""
from collections import Counter, defaultdict
from math import perm
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from evidence.model import book, rows, fits, distance, RESERVE, PARTS, write
from evidence.decisions import classify

SKIP = PARTS | {129, 130}
RULES = ('recorded', 'width15', 'trial', 'matched', 'minus1', 'plus1')


def collect(data, model):
    stretches = defaultdict(list)
    for scan, rr in data.items():
        for row in rr:
            if row.kind != 'line' or row.bad:
                continue
            ok, cuts, blocked = set(), defaultdict(list), set()
            sites = row.sites
            for i, (a, b, role, left, right) in enumerate(row.contexts(), 1):
                if role != 'line' or not -25 <= distance(a,b,role) <= 150:
                    continue
                ok.add(i)
                if a.reason in ('possible', 'clear'):
                    cuts['recorded'].append(i)
                if distance(a,b,role) >= 15:
                    cuts['width15'].append(i)
                action, grade, _ = classify(row, model, a, b, role, left, right)
                if grade == 'open':
                    blocked.add(i)
                elif action == 'space':
                    cuts['trial'].append(i)
            for rule in RULES:
                paired = rule in RULES[3:]
                margin = int(paired)
                shift = {'minus1': -1, 'plus1': 1}.get(rule, 0)
                usable = ok - blocked if rule == 'trial' else ok
                points = cuts['recorded' if paired else rule]
                stretch = []
                for i, j in zip(points, points[1:]):
                    if (all(x in usable for x in range(i-margin, j+margin+1))
                            and all(t.codes for t in sites[i-margin:j+margin])):
                        stretch.append(sites[i+shift:j+shift])
                    else:
                        if len(stretch) >= 2:
                            stretches[rule].append((scan, row.n, stretch))
                        stretch = []
                if len(stretch) >= 2:
                    stretches[rule].append((scan, row.n, stretch))
    return stretches


def form(group, strict):
    if strict:
        return tuple(tuple((m[1], m[2]) for m in site.ms) for site in group)
    return tuple(site.codes for site in group)


def expected(counts, n, k):
    # Ordered samples without replacement. Both ends are A, no A between.
    return (n-k-1) * sum(c*(c-1)*perm(n-c, k) for c in counts.values()) / perm(n,k+2)


def describe(pages, ref, prefix=''):
    scan, row, groups = ref
    p = pages[scan-1]
    sites = sum(groups, [])
    box = ' '.join(str(f(t.box[i] for t in sites))
                   for i, f in enumerate((min,min,max,max)))
    ink = ' '.join(f'{g[0].ink}-{g[-1].ink}' for g in groups)
    path = HERE.parents[3] / p['source']
    assert path.is_file()
    link = f"{HERE.parents[1]}/index.html#{scan}/{sites[0].ink}/{sites[0].ms[0][3]}"
    rec = dict(scan=scan, folio=p['label'], row=row, group_inks=ink,
               box=box, book=link, local=str(path), yale=p['yale'])
    return {prefix+k:v for k,v in rec.items()}


def winner(scores):
    return scores.most_common(1)[0][0]


def score(rule, stretches, strict, k, pages, examples):
    meta = dict(rule=rule, variants='kept' if strict else 'pooled', interveners=k)
    counts, hits = Counter(), Counter()
    both, left, right, last, full = (defaultdict(Counter) for _ in range(5))
    any_inner = Counter()
    examples_train = {}
    seen = defaultdict(set)
    for held in (False, True):
        for scan, row, groups in stretches:
            if (scan in RESERVE) != held or len(groups) < k+2:
                continue
            seq = tuple(form(g, strict) for g in groups)
            if held:
                counts['windows'] += len(seq)-k-1
                counts['expected'] += expected(Counter(seq), len(seq), k)
                seen['windows'].add(scan)
            for i in range(len(seq)-k-1):
                window = seq[i:i+k+2]
                a, inside, end = window[0], window[1:-1], window[-1]
                prefix = window[:-1]
                ref = (scan, row, groups[i:i+k+2])
                if not held:
                    if k not in (1,2):
                        continue
                    any_inner[inside] += 1
                    if end not in inside:
                        right[end][inside] += 1
                    last[inside[-1]][end] += 1
                    if a not in inside:
                        left[a][inside] += 1
                        full[prefix][end] += 1
                        if a == end:
                            both[a][inside] += 1
                            examples_train.setdefault(prefix, ref)
                    continue
                if a in inside:
                    continue
                counts['eligible'] += 1
                if a == end:
                    counts['returns'] += 1
                    seen['returns'].add(scan)
                if k not in (1,2):
                    continue
                for mode in ('middle', 'end'):
                    if mode == 'middle':
                        if a != end or not both[a]:
                            continue
                        guess = winner(both[a])
                        train_prefix = (a,)+guess
                        ok = guess == inside
                        controls = (winner(left[a]) == inside, winner(right[a]) == inside,
                                    winner(any_inner) == inside)
                    else:
                        if not both[a][inside]:
                            continue
                        train_prefix = prefix
                        ok = a == end
                        controls = (inside[-1] == end, winner(last[inside[-1]]) == end,
                                    winner(full[prefix]) == end)
                    hits[mode] += 1
                    hits[mode+'win'] += ok
                    seen[mode].add(scan)
                    if ok:
                        seen[mode+'win'].add(scan)
                    for j, success in enumerate(controls):
                        hits[mode+str(j)] += success
                    if rule == 'recorded':
                        examples.append(dict(**meta, hidden=mode, hit=int(ok),
                            training_returns=both[a][train_prefix[1:]],
                            training_prefixes=full[train_prefix].total(),
                            **describe(pages, ref), **describe(pages, examples_train[train_prefix], 'train_')))
    out = dict(**meta, scans=len(seen['windows']), windows=counts['windows'],
               eligible=counts['eligible'], returns=counts['returns'],
               return_scans=len(seen['returns']), shuffled=round(counts['expected'],3))
    preds = []
    if k in (1,2):
        for mode, keys in [('middle', ('left', 'right', 'overall')),
                           ('end', ('copy_previous', 'after_previous', 'after_prefix'))]:
            preds.append(dict(**meta, hidden=mode, possible=counts['returns' if mode=='middle' else 'eligible'],
                predicted=hits[mode], scans=len(seen[mode]), correct=hits[mode+'win'],
                winning_scans=len(seen[mode+'win']), controls=' '.join(keys),
                control_hits=' '.join(str(hits[mode+str(i)]) for i in range(3))))
    return out, preds


def main():
    pages = book()
    data = rows([p for p in pages if p['scan'] not in SKIP])
    model = next(fits(data, [0]))[1]
    stretches = collect(data, model)
    assert all([(s,r,len(g)) for s,r,g in stretches[rule]] ==
               [(s,r,len(g)) for s,r,g in stretches['matched']] for rule in RULES[4:])
    results, predictions, examples = [], [], []
    for strict in (True, False):
        for rule in RULES:
            for k in range(4):
                out, pred = score(rule, stretches[rule], strict, k, pages, examples)
                results.append(out)
                predictions.extend(pred)
    write(HERE/'returns.tsv', results)
    write(HERE/'predictions.tsv', predictions)
    if examples:
        write(HERE/'examples.tsv', examples)


if __name__ == '__main__':
    main()

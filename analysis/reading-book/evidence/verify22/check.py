"""Reproduce the two flank22 experiments from the frozen reading book."""
import csv
import gzip
import io
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
from importlib import import_module
from itertools import takewhile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3]))
base = import_module("analysis.reading-book.evidence.flank22.base")
DISCOVERY = 193
METHODS = ("fixed3", "exact", "backoff5")


@dataclass(frozen=True)
class Cut:
    scan: int
    row: int
    depth: int
    sites: tuple
    available: tuple
    unresolved: int
    far: tuple


def cuts(pages, step):
    pattern = base.TARGET[::step]
    for scan, row, sites, forms in base.fragments(pages):
        forms = forms[::step]
        sites = sites[::step]
        for i in range(3, len(forms)):
            if forms[i - 3:i] != pattern[-3:]:
                continue
            depth = max(j for j in range(3, min(7, i) + 1)
                        if forms[i - j:i] == pattern[-j:])
            known = tuple(takewhile(lambda t: t != '?', forms[i:i + 5]))
            j = i
            while j < len(forms) and forms[j] == '?':
                j += 1
            far = tuple(takewhile(lambda t: t != '?', forms[j:j + 2]))
            yield Cut(scan, row.n, depth, tuple(sites[i:max(i+3, j)]), known, j-i, far)


def candidates(cut, opposite_sizes):
    seq = cut.available
    if len(seq) >= 3:
        yield 'next', (), seq[:3]
    for n in (1, 2, 3):
        for size in opposite_sizes:
            if len(seq) >= n + size:
                yield 'mask', seq[n:n+size], seq[:n]


def predictor(data, strict):
    # Index training examples by their maximum matching depth. Queries combine
    # every bin at least as deep as requested, after removing the target leaf.
    pool = defaultdict(list)
    for c in data:
        if strict and (base.leaf(c.scan) == DISCOVERY or base.band(c.scan) == 0):
            continue
        for task, pair, truth in candidates(c, (0, 1, 2)):
            pool[task, pair, c.depth].append((base.leaf(c.scan), truth))

    @lru_cache(None)
    def lookup(leaf, task, pair, width, d):
        counter = Counter(v for k in range(d, 8)
                          for group, v in pool[task, pair, k]
                          if group != leaf and (not width or len(v) == width))
        if not counter:
            return d, 0, 0, ()
        winner = min(counter, key=lambda x: (-counter[x], x))
        return d, sum(counter.values()), counter[winner], winner

    def choose(leaf, task, pair, width, depth):
        result = [lookup(leaf, task, pair, width, d) for d in range(3, depth + 1)]
        supported = [r for r in result if r[1] >= 5]
        return result[0], result[-1], supported[-1] if supported else result[0]
    return choose


def cases(data, step, strict):
    choose = predictor(data, strict)

    def natural(x):
        return ' '.join(x[::step])

    def record(c, task, pair, truth, width_given=False):
        length = len(truth) or c.unresolved
        target = c.sites[:length][::step]
        leaf = base.leaf(c.scan)
        r = dict(train='restricted' if strict else 'other', side='right' if step == 1 else 'left',
                 task='given' if width_given else task, scan=c.scan, row=c.row,
                 leaf=leaf, reserve=int(base.band(c.scan) == 0), first=target[0].ink,
                 last=target[-1].ink, box=base.box(target), k=c.depth, length=length,
                 all3=int(len(c.available) == 5), far=natural(pair), truth=natural(truth))
        for name, result in zip(METHODS, choose(leaf, task, pair, length if width_given else 0, c.depth)):
            d, n, votes, guess = result
            r[name+'_d'] = d
            r[name+'_n'] = n
            r[name+'_votes'] = votes
            r[name+'_guess'] = natural(guess)
            r[name+'_hit'] = int(guess == truth) if truth else ''
            r[name+'_size'] = len(guess)
        return r

    for c in data:
        if base.leaf(c.scan) == DISCOVERY:
            continue
        if c.unresolved and c.depth >= 4:
            yield record(c, 'mask', c.far, ())
            yield record(c, 'mask', c.far, (), True)
            yield record(c, 'next', (), ())
        for task, pair, truth in candidates(c, (2,)):
            yield record(c, task, pair, truth)
            if task == 'mask':
                yield record(c, task, pair, truth, True)


def add_summary(totals, r):
    partitions = [('all', '*'), ('reserve', r['reserve']), ('leaf', r['leaf']),
                  ('k', r['k']), ('length', r['length']), ('k,length', (r['k'], r['length'])),
                  ('k,leaf', (r['k'], r['leaf'])),
                  ('k,reserve', (r['k'], r['reserve']))]
    for subset in ('any', 'all3') if r['all3'] else ('any',):
        for key, value in partitions:
            for name in METHODS:
                t = totals[r['train'], r['side'], r['task'], subset, key, value, name]
                t['cases'] += 1
                t['hit'] += r[name+'_hit']
                t['abstain'] += int(not r[name+'_n'])
                t['length_hit'] += int(r[name+'_size'] == r['length'])
                t['gain'] += int(r[name+'_hit'] > r['fixed3_hit'])
                t['loss'] += int(r[name+'_hit'] < r['fixed3_hit'])


def main():
    pages = base.edition()
    totals = defaultdict(Counter)
    unresolved = []
    six = Counter()
    with gzip.GzipFile(HERE/'known.tsv.gz', mode='wb', mtime=0) as raw, \
            io.TextIOWrapper(raw, encoding='utf-8', newline='') as f:
        writer = None
        for step in (1, -1):
            data = list(cuts(pages, step))
            for strict in (False, True):
                for r in cases(data, step, strict):
                    if not r['truth']:
                        unresolved.append(r)
                        continue
                    if r['task'] == 'next' and not strict:
                        opposite = base.TARGET[:3] if step == 1 else base.TARGET[-3:]
                        assert all(r[m+'_guess'] == ' '.join(opposite) for m in METHODS)
                        if r['fixed3_hit']:
                            six[r['scan'], r['row']] += step
                    if writer is None:
                        writer = csv.DictWriter(f, fieldnames=list(r), delimiter='\t', lineterminator='\n')
                        writer.writeheader()
                    writer.writerow(r)
                    add_summary(totals, r)
    selected = {(r['first'], r['last']) for r in unresolved if r['task'] == 'mask'}
    assert not any(six.values())
    assert len(selected) == 18 and all(k[0] <= k[1] for k in selected)
    base.write(HERE/'unknown.tsv', sorted(unresolved, key=lambda r:(r['first'], r['task'], r['train'])))
    headers = ('train', 'side', 'task', 'subset', 'split', 'value', 'method')
    rows = [dict(zip(headers, key), **counts) for key, counts in totals.items()]
    base.write(HERE/'summary.tsv', rows)
    for r in rows:
        if r['subset'] == 'any' and r['split'] == 'all':
            print(*r.values())


if __name__ == '__main__':
    main()

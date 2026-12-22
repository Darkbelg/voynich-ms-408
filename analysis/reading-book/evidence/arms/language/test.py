"""From analysis/reading-book run python3 -m evidence.arms.language.test."""
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from random import Random

from ..prepare import base
from ...model import PARTS, RESERVE, rows, table, write

HERE = Path(__file__).resolve().parent
LEFT = {75, 54, 63, 9}
OMIT = PARTS | {129, 130}
# Compare these alternatives independently. No claim of actual word starts.
COMPARISONS = {'G87': ((), (87,)), 'G1': ((87,), (1, 87))}


def swapped(data):
    pairs = {int(d['second']): int(d['first']) for d in table(HERE.parent/'orders.tsv')}
    assert len(set(pairs) | set(pairs.values())) == 2*len(pairs)
    done = set()
    for lines in data.values():
        for line in lines:
            for i, site in enumerate(line.sites.copy()):
                if site.ink in pairs:
                    ring = line.sites[i+1]
                    assert site.codes == (7,) and ring.codes == (87,)
                    assert ring.ink == pairs[site.ink] and site.seg == ring.seg and not site.reason
                    line.sites[i:i+2] = ring, site
                    # The break after the pair stays after the pair. Used only in the complete run check.
                    ring.reason, site.reason = '', ring.reason
                    done.add(site.ink)
    assert done == pairs.keys()


def label(x):
    return tuple(m[2] or m[1] for m in x.ms)


def ref(x):
    return ','.join(str(m[0]) + ('.'+str(m[3]) if m[3] else '')
                    + (''.join('='+str(i) for i in m[6]) if len(m) > 6 else '') for m in x.ms)


@dataclass(frozen=True)
class Case:
    scan: int
    row: int
    head: int
    prefix: tuple
    sites: tuple
    right: int = 3

    @property
    def tall(self):
        return self.sites[-self.right-1]

    def match(self, exact):
        left = label(self.sites[0]) if exact else self.sites[0].last
        tail = tuple(label(x) if exact else x.codes for x in self.sites[-self.right:])
        return (left, label(self.tall)), tail

    @property
    def gaps(self):
        return tuple(y.box[0]-x.box[2] for x, y in zip(self.sites[:-self.right-1], self.sites[1:-self.right]))


def collect(data, full=False):
    for scan, lines in data.items():
        if scan in OMIT:
            continue
        for line in lines:
            if line.kind != 'line' or line.bad:
                continue
            for i, tall in enumerate(line.sites):
                if tall.codes not in ((3,), (7,)):
                    continue
                j = i
                for code in (87, 1):
                    if j == 0 or line.sites[j-1].codes != (code,):
                        break
                    j -= 1
                if not j or line.sites[j-1].last not in LEFT:
                    continue
                end = i+3
                if full:
                    if line.sites[j-1].reason not in ('clear', 'possible'):
                        continue
                    end = j
                    while end < len(line.sites) and not line.sites[end].reason:
                        end += 1
                    if end <= i or end >= len(line.sites) or line.sites[end].reason not in ('clear', 'possible'):
                        continue
                if end >= len(line.sites):
                    continue
                window = tuple(line.sites[j-1:end+1])
                if all(x.codes and x.seg == tall.seg for x in window):
                    yield Case(scan, line.n, tall.first, tuple(x.first for x in window[1:1+i-j]), window, end-i)


def score(cases, head, name, exact, edition, pages, examples, full=False):
    trial = COMPARISONS[name]
    cases = [x for x in cases if x.head == head and x.prefix in trial]
    keys, strata = {}, defaultdict(list)
    for x in cases:
        key = x.match(exact)
        keys.setdefault(key, len(keys))
        strata[x.scan, key[0]].append((keys[key], trial.index(x.prefix), x))

    train, test = defaultdict(list), []
    for x in cases:
        k = keys[x.match(exact)]
        flag = trial.index(x.prefix)
        if x.scan in RESERVE:
            test.append((k, flag, x))
        else:
            train[k, flag].append(x)
    counts = Counter()
    types = defaultdict(set)
    for k, flag, x in test:
        same, alt = train[k, flag], train[k, 1-flag]
        counts['same'] += bool(same)
        counts['opposite'] += bool(alt)
        counts['both'] += bool(same and alt)
        counts['seen'] += bool(same or alt)
        counts['present'] += flag
        counts['opp_if_present' if flag else 'opp_if_absent'] += bool(alt)
        types[k].add(flag)
        if head == 7 and (not exact or full):
            y = alt[0] if alt else None
            ex = dict(edition=edition, window="run" if full else "three", candidate=name, present=flag, same_train=len(same),
                      opposite_train=len(alt))
            for z, tag in [(x, 'test'), (y, 'opposite')]:
                if not z:
                    continue
                p = pages[z.scan-1]
                ex.update({tag+'_'+key: value for key, value in dict(
                    scan=z.scan, folio=p['label'], row=z.row, head=z.tall.ink,
                    locations=' '.join(map(ref, z.sites)),
                    original_boxes=' '.join(','.join(map(str, s.box)) for s in z.sites),
                    local=str(HERE.parents[4]/p['source']), yale=p['yale']).items()})
            if y:
                ex['same_variants_and_full_left'] = int(x.match(True) == y.match(True))
            examples.append(ex)
    # Independently randomize which sites have the extra sign, keeping the count
    # fixed per scan, preceding context and tall variant. Recompute both sides.
    rng = Random(408)
    movable = []
    fixed = [0]*len(keys)
    const_test = []
    for (scan, _), group in strata.items():
        ids, flags, _ = zip(*group)
        if len(set(flags)) > 1 and len(set(ids)) > 1:
            movable.append((scan in RESERVE, ids, list(flags)))
        elif scan in RESERVE:
            const_test.extend(zip(ids, flags))
        else:
            for k, flag in zip(ids, flags):
                fixed[k] |= 1 << flag
    null = []
    for _ in range(999):
        found = fixed.copy()
        queries = const_test.copy()
        for reserve, ids, labels in movable:
            rng.shuffle(labels)
            if reserve:
                queries.extend(zip(ids, labels))
            else:
                for k, flag in zip(ids, labels):
                    found[k] |= 1 << flag
        null.append(sum(bool(found[k] & (2 >> flag)) for k, flag in queries))
    null.sort()
    return dict(edition=edition, window="run" if full else "three", head='G'+str(head), candidate=name, match='exact' if exact else 'main',
                train=len(cases)-len(test), test=len(test), scans=len({x.scan for _,_,x in test}),
                **counts, contexts=len(types), both_on_test=sum(len(v)==2 for v in types.values()),
                shuffle_low=null[24], shuffle_mid=null[499], shuffle_high=null[974])


def main():
    pages = base()
    data = rows(pages)
    results, examples, spaces = [], [], []
    for edition in ('before', 'review'):
        if edition == 'review':
            swapped(data)
        cases = list(collect(data))
        for name in COMPARISONS:
            for head, exact in [(7, False), (7, True), (3, False)]:
                results.append(score(cases, head, name, exact, edition, pages, examples))
        runs = list(collect(data, full=True))
        for name in COMPARISONS:
            results.append(score(runs, 7, name, True, edition, pages, examples, full=True))
        for subset in ('training', 'reserve'):
            for prefix in [(), (87,), (1, 87)]:
                gaps = [x.gaps for x in cases if x.prefix == prefix and x.head == 7
                        and (x.scan in RESERVE) == (subset == 'reserve')]
                spaces.append(dict(edition=edition, subset=subset,
                    extra_locations=len(prefix), n=len(gaps),
                    outer_wide=sum(g[0]>=20 for g in gaps),
                    internal_wide=sum(any(d>=20 for d in g[1:]) for g in gaps) if prefix else '',
                    outer_wide_only=sum(g[0]>=20 and all(d<20 for d in g[1:]) for g in gaps)))
    for row in results:
        for field in ('same','opposite','both','seen','present','opp_if_absent','opp_if_present'):
            row.setdefault(field,0)
    write(HERE/'scores.tsv', results)
    write(HERE/'spacing.tsv', spaces)
    fields = max(examples, key=len)
    write(HERE/'matches.tsv', [{k: row.get(k, '') for k in fields} for row in examples])


if __name__ == '__main__':
    main()

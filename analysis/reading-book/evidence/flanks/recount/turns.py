"""Edition 11. Run python3 -B -m evidence.flanks.recount.turns from analysis/reading-book."""
from collections import Counter, defaultdict
from hashlib import sha256
from ... import model


def group(sites, start, step):
    """Stop at the first qualifying outside gap in the same segment."""
    codes = []
    for i in range(start, start + step * 8, step):
        j = i + step
        if not 0 <= j < len(sites):
            return None
        a, b = sites[i], sites[j]
        if not a.codes or a.seg != b.seg:
            return None
        codes.append(a.codes)
        left, right = (a,b) if step == 1 else (b,a)
        gap = right.box[0] - left.box[2]
        if not -25 <= gap <= 150:
            return None
        if gap >= 20:
            return tuple(codes[::step]), j
    return None


def turns(pages):
    for scan, rows in model.rows(pages).items():
        if not 3 <= scan <= 206 or scan in model.PARTS | {129,130}:
            continue
        for row in rows:
            if row.kind != 'line' or row.bad or not model.trans(row):
                continue
            before = group(row.sites, len(row.sites)-1, -1)
            first = group(row.next.sites, 0, 1)
            if before and first:
                second = group(row.next.sites, first[1], 1)
                if second:
                    yield model.fold(scan), 'entry' if row.end else 'wrap', (before[0], first[0], second[0])


def keys(triple):
    return triple[1], triple[2], triple[1:], triple


def main():
    if sha256((model.HERE.parent/'readings.js').read_bytes()).hexdigest() == (
        'f41f2743d04dc2c2b477f62ec8b07b792cd79985b8d6c7b23ff98ef50e8e05cc'):
        data=model.book()
    else:
        from ...carry.previous import pages
        data=pages('edition11')
    obs = list(turns(data))
    folds = defaultdict(set)
    for f, kind, triple in obs:
        if f:
            for i, key in enumerate(keys(triple)):
                folds[kind, i, key].add(f)
    print('sample test train turns first second both all_three')
    for target in ('development','reserve'):
        for test in ('entry','wrap'):
            tests = [(f,t) for f,k,t in obs if k == test and (f == 0) == (target == 'reserve')]
            for train in ('entry','wrap'):
                hits = Counter(i for f,t in tests for i,key in enumerate(keys(t))
                               if folds[train,i,key] - {f})
                print(target, test, train, len(tests), *(hits[i] for i in range(4)))


if __name__ == '__main__':
    main()

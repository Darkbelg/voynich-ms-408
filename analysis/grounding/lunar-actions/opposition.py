"""Look for interchangeable neighbours or edge components in the visual index."""
import csv
from collections import defaultdict, Counter
from itertools import combinations, chain
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    with (HERE / name).open() as f:
        yield from csv.DictReader(f, delimiter='\t')


def prepare():
    groups = defaultdict(list)
    byrun = {}
    for r in read('../bull-test/inventory.tsv'):
        r['ok'] = not (r['flags'] or '1' in r['tentative'] or '?' in r['codes'])
        r['firm'] = 'possible' not in (r['before'] + r['after'])
        r['unit'] = r['scan']
        r['set'] = 'outside'
        byrun[r['run']] = r
        if not 127 <= int(r['scan']) <= 134:
            groups[r['scan'], r['segment']].append(r)
    for s in read('../centres/rings.tsv'):
        r = byrun[s['run']]
        assert r['codes'] == s['codes'] and r['ok'] == bool(int(s['known']))
        r['unit'] = s['sign']
        r['set'] = 'early' if int(r['scan']) <= 130 else 'late'
        r['folio'] = s['folio']
        groups[s['folio'], s['band']].append(r)
    return list(groups.values())


def records(groups, firm=False, intact=False):
    for line in groups:
        for i, r in enumerate(line):
            if not r['ok'] or (firm and not r['firm']):
                continue
            if i or r['set'] != 'outside':
                q = line[i-1]
                if q['ok'] and (not firm or q['firm']):
                    yield 'before', r['codes'], q['codes'], q, r
                    yield 'after', q['codes'], r['codes'], r, q
            codes = r['codes'].split()
            inks = r['inks'].split()
            if len(codes) >= 4:
                if not intact or inks[0] != inks[1]:
                    yield 'initial', ' '.join(codes[1:]), codes[0], r, r
                if not intact or inks[-1] != inks[-2]:
                    yield 'final', ' '.join(codes[:-1]), codes[-1], r, r


def analyse(rows):
    table = defaultdict(lambda: defaultdict(set))
    for pos, ctx, alt, r, q in rows:
        table[pos, ctx][alt].add(r['unit'])
    pairs = defaultdict(set)
    for (pos, ctx), cells in table.items():
        for a,b in combinations(sorted(cells), 2):
            if len(cells[a] | cells[b]) > 1:
                pairs[pos,a,b].add(ctx)
    return pairs, table


def search(groups, firm=False, intact=False):
    parts = defaultdict(list)
    for line in records(groups, firm, intact):
        parts[line[3]['set']].append(line)
    early, late = parts['early'], parts['late']
    p, pe = analyse(early)
    t, te = analyse(late)
    both, _ = analyse(early + late)
    print('firm', firm, 'intact', intact)
    for mode in ('before', 'after', 'initial', 'final'):
        print(mode, 'observations', *[sum(r[0]==mode for r in data) for data in (early, late)],
              'contexts/pair histograms', *[dict(Counter(len(v) for k,v in z.items() if k[0]==mode)) for z in (p,t,both)])
    for key in sorted(p, key=lambda x: -len(p[x])):
        if len(p[key]) < 2:
            continue
        print(key, len(p[key]), len(t.get(key,())), 'new',len(t.get(key,set())-p[key]))
        if key in t:
            for cells, values in ((pe,p[key]), (te,t[key])):
                print(' ',[(c,len(cells[key[0],c])) for c in sorted(values)])
    return parts, p, t


def controls(parts):
    from random import Random
    from statistics import median
    rng = Random(408)
    key = ('final','G54','G63')
    def score(lines):
        pairs, table = analyse(lines)
        v = pairs.get(key,set())
        return (len(v),sum(len(table['final',c])==2 for c in v),
                max(map(len,pairs.values()),default=0))
    counts = Counter()
    pool = defaultdict(list)
    for part, lines in parts.items():
        finals = [rec for rec in lines if rec[0]=='final']
        if part=='outside':
            for rec in finals:
                pool[rec[3]['scan']].append(rec)
            pairs, table = analyse(finals)
            print('other endings',Counter(r[2] for r in finals if r[1]=='G87 G3 G296 G87'))
        else:
            counts.update(rec[3]['unit'] for rec in finals)
    rings = [rec for part in ('early','late') for rec in parts[part] if rec[0]=='final']
    observed = score(rings)
    print('outside scans',len(pool),'target sizes',counts,'observed',observed,'outside',score(chain.from_iterable(pool.values())))
    samples = []
    for _ in range(1000):
        chosen = set()
        subset = []
        for n in sorted(counts.values(), reverse=True):
            i = rng.choice([i for i in pool if i not in chosen and len(pool[i])>=n])
            chosen.add(i)
            j = rng.randrange(len(pool[i])-n+1)
            subset.extend(pool[i][j:j+n])
        samples.append(score(subset))
    for k, values in enumerate(zip(*samples)):
        print(k,'median',median(values),'range',min(values),max(values),'at least observed',sum(x>=observed[k] for x in values))


def shuffles(groups):
    from random import Random
    from statistics import median
    rng = Random(408)
    wheels = [line[:] for line in groups if line[0]['set']!='outside']
    outcomes = []
    for _ in range(500):
        for line in wheels:
            active = [r for r in line if r['ok']]
            rng.shuffle(active)
            line[:] = [active.pop() if r['ok'] else r for r in line]
        early, late = [], []
        for rec in records(wheels):
            if rec[0] in ('before','after'):
                (early if rec[3]['set']=='early' else late).append(rec)
        p, _ = analyse(early)
        t, _ = analyse(late)
        keys = [k for k in p if len(p[k])>=2]
        outcomes.append((len(keys),sum(k in t for k in keys)))
    print('shuffled bands, medians',list(map(median,zip(*outcomes))), 'zero repeats',sum(n==0 for _,n in outcomes))


if __name__ == '__main__':
    groups = prepare()
    search(groups)
    for firm in (False,True):
        parts, p, t = search(groups, firm, True)
        controls(parts)
    shuffles(groups)

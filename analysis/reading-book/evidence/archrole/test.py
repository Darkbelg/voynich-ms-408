"""Run from analysis/reading-book with python3 -B -m evidence.archrole.test."""
import argparse
import hashlib
import json
import random
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import product
from statistics import mean

from ..distances.find import HERE, table, full, gap, valid
from ..flanks.test import split, name

POCKET = (75,)
ARCH = (57, 8, 8, 9)
TENTH = 'cd89615ca876232126852a7dd942ff530d397f4c81a7c4b7e1187119c3b5a210'


def tenth():
    raw = (HERE.parent/'readings.js').read_text()
    data = json.loads(raw.split('=',1)[1].rstrip(';\n'))
    if hashlib.sha256(raw.encode()).hexdigest() != TENTH:
        from ..carry.previous import restore
        return restore(data,'edition10')
    assert hashlib.sha256(raw.encode()).hexdigest() == TENTH
    return data['pages']


@dataclass(frozen=True)
class Case:
    scan: int
    row: int
    edge: str
    left: tuple
    right: tuple
    tags: tuple
    d: int
    shape: tuple
    primary: bool
    strict: bool
    ref: str

    @property
    def wide(self):
        return self.d >= 20

    @property
    def arch(self):
        return self.shape == ARCH


def cases(ps, extra):
    for _, s, page, r in valid(ps):
        if not extra and split(s) < 0:
            continue
        sites = r.sites
        for i in range(len(sites)-3):
            a, b, x, c = sites[i:i+4]
            if b.codes != (64,) or not (a.codes and x.codes and c.codes):
                continue
            if len({a.seg, b.seg, x.seg, c.seg}) != 1:
                continue
            d = gap(a,b)
            if not -25 <= d <= 150:
                continue
            # The two intervals touching x serve only to define comparison sets.
            primary = -25 <= gap(b,x) < 20 and 20 <= gap(x,c) <= 150
            strict = primary and gap(b,x) <= 6 and not 7 <= d <= 19
            start = i == 0 or sites[i-1].seg != a.seg
            end = i+4 == len(sites) or sites[i+4].seg != a.seg
            edge = ('first' if r.n == 1 else 'both' if start and end else
                    'start' if start else 'end' if end else 'inside')
            ref = f'{page["label"]} {s}/{b.ink}/{b.part} → {x.ink}/{x.part}'
            yield Case(s,r.n,edge,a.codes,c.codes,(full(a),full(b),full(c)),
                       d,x.codes,primary,strict,ref)


def counts(data):
    for wide in (False, True):
        tally = Counter(x.shape for x in data if x.wide == wide)
        yield (tally[POCKET], tally[ARCH], tally.total()-tally[POCKET]-tally[ARCH])


def comparisons(xs, tags=False):
    """Pairs can reuse locations. Give each informative scan equal weight."""
    groups = defaultdict(lambda: ([], []))
    for x in xs:
        key = x.tags if tags else (x.left, x.right)
        groups[x.scan, key][x.wide].append(x)
    for narrow, wide in groups.values():
        for a,b in product(narrow,wide):
            if a.row != b.row:
                yield a,b


def matched(xs, tags, detail):
    byscan = defaultdict(Counter)
    for a,b in comparisons(xs,tags):
        result = int(b.arch)-int(a.arch)
        byscan[a.scan][result] += 1
        if detail:
            print('match', result, a.tags, a.row, a.ref, a.d, a.shape,
                  b.tags, b.row, b.ref, b.d, b.shape)
    total = sum(byscan.values(),Counter())
    rates = [x[1]/(x[1]+x[-1]) for x in byscan.values() if x[1]+x[-1]]
    return (total[1],total[-1],total[0],len(rates),round(mean(rates),4) if rates else '-')


def predictor(train):
    # Store only the visible features and the class counts. No location features.
    base = mean(int(x.arch) for x in train)
    counts = defaultdict(Counter)

    def keys(x):
        return (x.wide,), (x.left,x.right), (x.left,x.right,x.wide)

    for x in train:
        for k in keys(x):
            counts[k][x.arch] += 1

    def predict(x):
        yield base
        yield int(x.wide)
        for k in keys(x):
            table = counts[k]
            yield (table[True]+10*base)/(table.total()+10)
        table = counts[(x.wide,)]
        gap_rate = (table[True]+10*base)/(table.total()+10)
        cell = counts[x.left,x.right,x.wide]
        yield (cell[True]+10*gap_rate)/(cell.total()+10)
    return predict


def score(xs, fits):
    byscan = defaultdict(list)
    for x in xs:
        probs = list(fits[split(x.scan)](x))
        correct = [.5 if p == .5 else int((p > .5) == x.arch) for p in probs]
        errors = [(p-x.arch)**2 for p in probs]
        byscan[x.scan].append(correct+errors)
    avgs = [list(map(mean,zip(*values))) for values in byscan.values()]
    if not avgs:
        return
    print('  scans',len(avgs),'binary',len(xs),'accuracy, Brier:',
          *(round(mean(col),5) for col in zip(*avgs)))
    # Paired differences in scan means. Conditional on the fixed predictions.
    for j in (0,6):
        for k,l in [(4,3),(5,2),(5,3),(2,0)]:
            delta = [v[j+k]-v[j+l] for v in avgs]
            rng = random.Random(64)
            sample = sorted(sum(rng.choices(delta,k=len(delta)))/len(delta) for _ in range(5000))
            print('  ', 'accuracy' if not j else 'Brier', k,'-',l,
                  *(round(d,5) for d in (mean(delta),sample[125],sample[4874])))


def report(data, samples, detail):
    for mode in ('primary','strict','unfiltered'):
        pool = [x for x in data if mode == 'unfiltered' or getattr(x,mode)]
        binary = [x for x in pool if x.shape in (POCKET,ARCH)]
        fits = {f: predictor([x for x in binary if split(x.scan)>0 and split(x.scan)!=f])
                for f in set(split(x.scan) for x in binary)}
        for sample in samples:
            selected = [x for x in pool if name(split(x.scan)) == sample]
            print(mode,sample,'(pocket arch other) smaller, wide. Matches (win loss same nscan rate)')
            for edge in ('all','inside','first','start','end','both'):
                part = [x for x in selected if edge=='all' or x.edge==edge]
                if not part:
                    continue
                xs = [x for x in part if x.shape in (POCKET,ARCH)]
                print(edge, *counts(part), matched(xs,False,detail and edge=='all'),
                      'tagged',matched(xs,True,False))
                if edge in ('all','inside'):
                    print('  fixed correct',sum(x.arch == x.wide for x in xs),
                          'of',len(xs),'two-choice or',len(part),'all')
                    score(xs,fits)
                if edge=='all':
                    for wide in (False,True):
                        print('  wide',wide,Counter(x.shape for x in part if x.wide==wide).most_common(5))
            if mode=='primary' and sample=='extra':
                for s in sorted({x.scan for x in selected}):
                    print(s,*counts([x for x in selected if x.scan==s]))


def margin(ps, samples):
    tail = defaultdict(Counter)
    for _, s, page, r in valid(ps):
        sample = name(split(s))
        if sample not in samples or len(r.sites) < 3:
            continue
        a,b,x = r.sites[-3:]
        if not (a.codes and b.codes == (64,) and x.codes and a.seg == b.seg == x.seg):
            continue
        if -25 <= gap(a,b) <= 150 and -25 <= gap(b,x) < 20:
            tail[sample,gap(a,b)>=20][x.codes] += 1
    for sample in samples:
        for wide in (False,True):
            t = tail[sample,wide]
            print('row-final',sample,wide,t[POCKET],t[ARCH],t.total()-t[POCKET]-t[ARCH])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--extra', action='store_true')
    parser.add_argument('--matches', action='store_true')
    args = parser.parse_args()
    ps = tenth()
    print('input',TENTH)
    data = list(cases(ps,args.extra))
    print('selected',hashlib.sha256(repr(data).encode()).hexdigest())
    samples = ['extra'] if args.extra else ['development','reserve']
    print('Model order: base, fixed, gap, neighbours, joint, joint pooled by gap')
    report(data,samples,args.matches)
    margin(ps,samples)

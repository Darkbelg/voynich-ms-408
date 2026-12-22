"""Predict preceding groups from held-out openings in book order."""
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import combinations
from math import log2
from pathlib import Path
from statistics import mean
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import model


def group(seq, step):
    """Read from a proposed boundary outwards to the first wide interval."""
    for i, (a, b) in enumerate(zip(seq, seq[1:]), 1):
        if i > 8 or a.seg != b.seg or not a.codes:
            break
        d = model.distance(a, b, 'line') if step == 1 else model.distance(b, a, 'line')
        if 20 <= d <= 150:
            return tuple(seq[:i])
        if not -25 <= d < 20:
            break
    return ()


@dataclass
class Cut:
    scan: int
    row: int
    kind: str
    left: tuple
    right: tuple
    previous: tuple
    gap: object

    def sides(self):
        return self.left, self.right

    def edges(self):
        return tuple(v[0].codes for v in self.sides())

    def lengths(self):
        return tuple(map(len, self.sides()))

    def tags(self):
        return tuple(tuple(m[2] for m in v[0].ms) for v in self.sides())

    def adjacent(self):
        return tuple(tuple(a.codes for a in v[:2]) for v in self.sides())

    def ink(self):
        return self.left[0].ink

    def ids(self, prev=False):
        return {s.ink for s in self.left + self.right + (self.previous if prev else ())}


def collect(rows):
    for row in rows:
        if row.kind != 'line' or row.bad:
            continue
        seq = row.sites
        for n in range(1, len(seq)+1):
            if n == len(seq):
                if not model.trans(row):
                    continue
                kind, gap, following = ('end' if row.end else 'wrap'), '', row.next.sites
            else:
                if seq[n-1].seg != seq[n].seg:
                    continue
                gap = model.distance(seq[n-1], seq[n], 'line')
                status = model.training(gap)
                if status is None:
                    continue
                kind, following = ('wide' if status else 'close'), seq[n:n+9]
            before = seq[max(0,n-17):n][::-1]
            l, r = group(before, -1), group(following, 1)
            if l and r:
                yield Cut(row.s, row.n, kind, l, r, group(before[len(l):], -1), gap)


def keys(v):
    codes = tuple(a.codes for a in v)
    for i in range(1, len(codes)+1):
        yield codes[:i]
    yield codes + ('whole',)


class Fit:
    def __init__(self, turns):
        self.counts = defaultdict(Counter)
        self.count = Counter()
        for c in turns:
            self.count[c.kind] += 1
            for side, v in enumerate(c.sides()):
                for key in keys(v):
                    self.counts[side, key][c.kind] += 1
        self.base = self.count['end']/sum(self.count.values())

    def rate(self, side, v):
        p = self.base
        for key in keys(v):
            freq = self.counts.get((side, key), {})
            if freq:
                p = (freq.get('end', 0) + 5*p)/(sum(freq.values())+5)
            if key[-1] == 'whole':
                counts = (freq.get('end', 0), freq.get('wrap', 0))
        return round(log2(p/(1-p)*(1-self.base)/self.base), 9), counts

    def score(self, c):
        c.closing, c.lcount = self.rate(0, c.left)
        c.opening, c.rcount = self.rate(1, c.right)
        c.back = self.rate(0, c.previous)[0] if c.previous else None


def vote(a, b):
    return int(a > b) + .5*(a == b)


def points(v):
    return ','.join(str(a.ink) for a in v)


def coords(v):
    return ' '.join(str(f(a.box[i] for a in v)) for i, f in enumerate([min,min,max,max]))


def site(c, p, sample):
    v = c.left[::-1]+c.right
    return dict(sample=sample,scan=c.scan,folio=p['label'],row=c.row,kind=c.kind,ink=c.ink(),
                part=c.left[0].part,opening_ink=c.right[0].ink,gap=c.gap,
                window=points(v),box=coords(v),before_box=coords(c.left[:1]),
                after_box=coords(c.right[:1]),length_left=len(c.left),length_right=len(c.right),
                closing=c.closing,opening=c.opening,earlier=c.back,
                closing_ends=c.lcount[0],closing_wraps=c.lcount[1],
                opening_ends=c.rcount[0],opening_wraps=c.rcount[1],
                photo=str(HERE.parents[3]/p['source']),yale=p['yale'])


def pairs(cuts):
    strata = defaultdict(list)
    for c in cuts:
        strata[c.edges()].append(c)
    for group in strata.values():
        for a,b in combinations(group,2):
            if a.opening == b.opening or a.ids() & b.ids():
                continue
            if b.opening > a.opening:
                a,b = b,a
            yield a,b


def run():
    pages = model.book()
    info = {p['scan']:p for p in pages}
    data = {s:list(collect(rr)) for s,rr in model.rows(pages).items()
            if s not in model.PARTS | {129,130} and 3<=s<=206}
    tallies = defaultdict(list)
    windows, choices, training = [], [], []
    for fold in [1,2,3,4,5,6,0]:
        sample = 'development' if fold else 'reserve'
        fit = Fit(c for s,cs in data.items() if model.fold(s) not in (0,fold)
                  for c in cs if c.kind in ('end','wrap'))
        training.append(dict(fold=fold,train_ends=fit.count['end'],train_wraps=fit.count['wrap']))
        for s,cs in data.items():
            if model.fold(s) != fold:
                continue
            bykind = defaultdict(list)
            for c in cs:
                fit.score(c)
                bykind[c.kind].append(c)
                if c.kind != 'close':
                    windows.append(site(c, info[s], sample))
            for a in bykind['end']:
                for b in bykind['wrap']:
                    if a.ids() & b.ids():
                        continue
                    for feature in ['opening','closing']:
                        tallies[sample,'turn',feature,s].append(vote(getattr(a,feature),getattr(b,feature)))
            for kind in ['wide','close']:
                for a,b in pairs(bykind[kind]):
                    score = vote(a.closing,b.closing)
                    strong = a.opening >= 1 > b.opening
                    lengths = a.lengths()==b.lengths()
                    triples = a.adjacent()==b.adjacent() and min(a.lengths()) >= 2
                    previous = a.previous and b.previous and not a.ids(True) & b.ids(True)
                    for name,ok in [('edges',True),('lengths',lengths),('triples',triples),
                                    ('strong',strong),('tags',a.tags()==b.tags()),('with_earlier',previous)]:
                        if ok:
                            tallies[sample,kind,name,s].append(score)
                    if previous:
                        tallies[sample,kind,'earlier',s].append(vote(a.back,b.back))
                    if kind=='wide':
                        choices.append(dict(sample=sample,scan=s,stronger=a.ink(),weaker=b.ink(),
                                            difference_opening=round(a.opening-b.opening,6),
                                            difference_closing=round(a.closing-b.closing,6),
                                            strong=int(strong),lengths=int(lengths),triples=int(triples),
                                            score=score,earlier=vote(a.back,b.back) if previous else ''))
    scans = []
    summaries = defaultdict(list)
    for (sample,kind,test,s),vals in sorted(tallies.items()):
        scans.append(dict(sample=sample,kind=kind,test=test,scan=s,pairs=len(vals),
                          wins=vals.count(1),ties=vals.count(.5),losses=vals.count(0),
                          fraction=round(mean(vals),7)))
        summaries[sample,kind,test].append(vals)
    totals = []
    for (sample,kind,test),cells in summaries.items():
        rates = list(map(mean,cells))
        vals = [v for a in cells for v in a]
        totals.append(dict(sample=sample,kind=kind,test=test,scans=len(cells),pairs=len(vals),
                           wins=vals.count(1),ties=vals.count(.5),losses=vals.count(0),
                           positive=sum(v>.5 for v in rates),negative=sum(v<.5 for v in rates),
                           fraction=round(mean(rates),7)))
    assert len({c['ink'] for c in windows}) == len(windows)
    for name,table in [('training',training),('sites',windows),('choices',choices),
                       ('scans',scans),('totals',totals)]:
        model.write(HERE/f'{name}.tsv',table)


if __name__ == '__main__':
    run()

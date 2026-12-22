"""Recompute the six-position test from edition 18. Run with python3 -B replicate.py."""
from collections import Counter, defaultdict
from csv import writer
from math import log2, fsum
from pathlib import Path
import gzip
import sys

HERE = Path(__file__).resolve().parent
NEUTRAL = '--neutral' in sys.argv
PREFIX = 'neutral-' if NEUTRAL else ''
sys.path.insert(0, str(HERE.parents[2]))
from evidence.link19.base import edition, rows, eligible, BAN, panel, leaf, full, gap, SHA


def category(bits):
    if not bits[-1]:
        return 'other'
    return 'split' if any(bits[:-1]) else 'whole'


def examples(pages, reverse):
    for p in pages:
        s = p['scan']
        if s in BAN or not 3 <= s <= 206:
            continue
        band = panel(s)
        for r in rows([p]).get(s, []):
            if not eligible(r, p):
                continue
            for i in range(len(r.sites) - 5):
                group = r.sites[i:i+6]
                if len({a.seg for a in group}) != 1:
                    continue
                gaps = [gap(a,b) for a,b in zip(group,group[1:])]
                if min(gaps)<-25 or max(gaps)>150:
                    continue
                dots = [p['evidence'][a.idx][0]=='space' for a in group[:-1]]
                if reverse:
                    group.reverse()
                    gaps.reverse()
                    dots.reverse()
                mask = group[4]
                flank = group[:4]+group[-1:]
                if not all(t.codes for t in flank):
                    continue
                y = full(mask)
                if not mask.codes and y != '?':
                    continue
                # Ordered by increasing context size: right, nearest left, next left ...
                key = tuple(full(t) for t in reversed(flank))
                if NEUTRAL:
                    key = tuple("+".join("G3" if part in ("G3a","G3b","G3u") else part for part in t.split("+")) for t in key)
                yield band, (s,r.n,mask.ink,category(dots),category([d>=15 for d in gaps]),key,y)


def estimate(data, held):
    counts = defaultdict(Counter)
    global_count = Counter()
    for b, records in data.items():
        if b and b != held:
            for *_, key, y in records:
                if y != '?':
                    global_count[y] += 1
                    for j in range(2,6):
                        counts[key[:j]][y] += 1

    def winner(nums):
        return min(nums, key=lambda a: (-nums[a],-global_count[a],a))

    base = winner(global_count)
    total = sum(global_count.values())
    for s,r,ink,book,box,key,y in data[held]:
        pair = counts.get(key[:2])
        if not pair:
            predictions = [(base,0,global_count[y],total)]*4
        else:
            denominator = pair.total()
            nums = dict(pair)
            best = winner(nums)
            predictions = [(best, denominator, pair[y], denominator)]
            for j in range(3,6):
                extended = counts.get(key[:j])
                support = extended.total() if extended else 0
                if extended:
                    # For a previous probability A/B, use (4A + n_y B)/((4+n)B).
                    for k in nums:
                        nums[k] = 4*nums[k] + extended[k]*denominator
                    denominator *= (4+support)
                    best = winner(nums)
                predictions.append((best,support,nums.get(y,0),denominator))
        yield s,r,ink,book,box,key,y,predictions


class Stats:
    def __init__(self):
        self.hits = [0]*4
        self.logs = [[] for _ in range(4)]
        self.gained = self.lost = self.n = 0

    def add(self,y,predictions):
        self.n += 1
        self.gained += predictions[3][0]==y and predictions[1][0]!=y
        self.lost += predictions[3][0]!=y and predictions[1][0]==y
        for j,(best,_,a,b) in enumerate(predictions):
            self.hits[j] += best==y
            self.logs[j].append(log2(max(1e-6,a/b)))

    def row(self):
        logs = [fsum(x)/self.n for x in self.logs]
        return [self.n,*self.hits,self.gained,self.lost,*logs,logs[3]-logs[1]]

    def deltas(self):
        return [(self.gained-self.lost)/self.n,(fsum(self.logs[3])-fsum(self.logs[1]))/self.n]


def aggregate(matches, out, direction, split, kind):
    pairs = [d for d in matches.values() if len(d)==2]
    for scheme in ['uniform','minimum','pooled']:
        weights = [dict(uniform=1,minimum=min(p['split'].n,p['whole'].n),
                        pooled=p['whole'].n+p['split'].n)[scheme] for p in pairs]
        for cls in ['whole','split']:
            vals = [p[cls].deltas() for p in pairs]
            out.writerow([direction,split,kind,scheme,cls,len(pairs),sum(p[cls].n for p in pairs),
                          sum(weights),*[fsum(w*v[j] for w,v in zip(weights,vals))/sum(weights)
                                         for j in range(2)]])


def run(pages,direction,summary,matched):
    data = defaultdict(list)
    for band,row in examples(pages,direction=='reverse'):
        data[band].append(row)
    stats = defaultdict(Stats)
    matches = defaultdict(lambda:defaultdict(lambda:defaultdict(Stats)))
    with gzip.open(HERE/(PREFIX+direction+'.tsv.gz'),'wt',compresslevel=5) as f:
        out = writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(['scan','row','ink','band','book','box','target',
                      *(k+str(j) for j in range(1,5) for k in ('pick','support','num','den'))])
        for held in sorted(data):
            split = 'reserve' if not held else 'development'
            unknown = known = 0
            for s,r,ink,book,box,key,y,predictions in estimate(data,held):
                out.writerow([s,r,ink,held,book,box,y,*[x for p in predictions for x in p]])
                if y=='?':
                    unknown += 1
                    continue
                known += 1
                for kind,cls in [('all','all'),('book',book),('box',box)]:
                    for ll in ('all',str(leaf(s))):
                        stats[split,kind,cls,ll].add(y,predictions)
                    if cls in ('whole','split'):
                        matches[split,kind][key[:3]][cls].add(y,predictions)
            print(direction,held,known,unknown,flush=True)
    for key,v in sorted(stats.items()):
        summary.writerow([direction,*key,*v.row()])
        if key[-1]=='all':
            print(direction,*key[:3],*v.row(),flush=True)
    for (split,kind),m in matches.items():
        aggregate(m,matched,direction,split,kind)


if __name__ == '__main__':
    print('Edition 18', SHA)
    pages = edition()
    with (HERE/(PREFIX+'totals.tsv')).open('w') as f, (HERE/(PREFIX+'matched.tsv')).open('w') as g:
        summary,matched = [writer(t,delimiter='\t',lineterminator='\n') for t in (f,g)]
        summary.writerow(['direction','set','definition','group','leaf','n','right1','right2','right3',
                          'right4','gain4over2','loss4over2','log2p1','log2p2','log2p3','log2p4','bits4over2'])
        matched.writerow(['direction','set','definition','weight','group','contexts','n','sum_weight',
                          'deltaAccuracy','deltaBits'])
        for direction in ['forward','reverse']:
            run(pages,direction,summary,matched)

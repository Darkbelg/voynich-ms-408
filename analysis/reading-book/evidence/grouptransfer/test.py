"""Cross-scan recurrence against within-length exchanges of right halves."""
import csv
import hashlib
import json
from bisect import bisect_left
from collections import defaultdict
from itertools import groupby, pairwise
from pathlib import Path
from typing import NamedTuple

HERE = Path(__file__).resolve().parent
BOOK = HERE.parents[1] / 'readings.js'
ROOT = HERE.parents[3]
RESERVE = {n for a,b in [(37,40),(73,76),(101,104),(119,120),(131,132),(145,148),
                        (167,168),(175,176),(191,192),(199,200)] for n in range(a,b+1)}
SKIP = {128,129,130,132,156,164,165,171,179,181}
BANDS = [42,82,120,158,182,206]


class Location(NamedTuple):
    ink: int
    base: tuple
    tags: tuple
    box: tuple
    gap_before: str


class Span(NamedTuple):
    scan: int
    row: int
    window: tuple  # two extra physical locations at each end

    def segment(self, shift):
        start = 1+shift
        return self.window[start:start+len(self.window)-2]


def box(boxes):
    return tuple(op(b[i] for b in boxes) for i,op in enumerate((min,min,max,max)))


def spans(pages,contexts):
    for pg in pages:
        scan = pg['scan']
        if scan in SKIP:
            continue
        flags = iter(pg['divisions'])
        for row,kind,runs in pg['lines']:
            divisions = [next(flags) for run in runs]
            if kind != 'line' or 'inside' in divisions:
                continue
            for _,fragment in groupby(runs,key=lambda r:r[1]):
                loc,recorded = [],[]
                for run in fragment:
                    if loc:
                        recorded.append(len(loc))
                    for j,(ink,items) in enumerate(groupby(run[5],key=lambda m:m[0])):
                        signs = list(items)
                        good = all(m[1]!='?' and not m[4] for m in signs)
                        loc.append(Location(ink,tuple(m[1] for m in signs) if good else (),
                            tuple(m[2] or m[1] for m in signs),box([m[5] for m in signs]),
                            run[2] if j==0 else ''))
                assert len(loc)==len(set(x.ink for x in loc))
                # Follow-up only. Test whether a flank occurs anywhere in development.
                if scan not in RESERVE:
                    seq = tuple(x.base for x in loc)
                    for n in range(4,9):
                        for i in range(len(seq)-n):
                            if all(seq[i:i+n+1]):
                                contexts.add(seq[i:i+n+1])
                gaps = [b.box[0]-a.box[2] for a,b in pairwise(loc)]
                cuts = [i for i,d in enumerate(gaps,1) if not -25<=d<20]
                for mode,limits in [('wide',cuts),('recorded',recorded)]:
                    for i,j in pairwise(limits):
                        if not (4<=j-i<=8 and i>=2 and j+2<=len(loc)):
                            continue
                        if mode=='wide' and not all(20<=gaps[x-1]<=150 for x in (i,j)):
                            continue
                        if all(x.base for x in loc[i-2:j+2]):
                            yield mode,Span(scan,row,tuple(loc[i-2:j+2]))
        assert next(flags,None) is None


def write(name,rows):
    with (HERE/name).open('w',newline='') as f:
        out = csv.DictWriter(f,fieldnames=rows[0],delimiter='\t',lineterminator='\n')
        out.writeheader()
        out.writerows(rows)


def reference(pages,span,shift):
    seq = span.segment(shift)
    pg = pages[span.scan]
    return dict(scan=span.scan,folio=pg['label'],row=span.row,first=seq[1].ink,last=seq[-2].ink,
        left=seq[0].ink,right=seq[-1].ink,box=' '.join(map(str,box([x.box for x in seq]))),
        intervals=' '.join(str(b.box[0]-a.box[2]) for a,b in pairwise(seq)),
        splits=' '.join(f'{i}{m.gap_before}' for i,m in enumerate(seq[2:-1],1) if m.gap_before),
        local=ROOT/pg['source'],yale=pg['yale'])


def evaluate(pages,data,mode,tags,shift,results,examples,contexts):
    def forms(s):
        return tuple(x.tags if tags else x.base for x in s.segment(shift))
    train = defaultdict(list)
    test = []
    for span in data:
        if span.scan in RESERVE:
            test.append(span)
        else:
            train[forms(span)[1:-1]].append(span)
    lex = {}
    for key,rows in train.items():
        edges = [forms(s) for s in rows]
        lex[key] = ({x[0] for x in edges},{x[-1] for x in edges},len(rows))

    def score(f):
        match = lex.get(f[1:-1])
        if match is None:
            return (0,0,0,0)
        left,right,n = match
        strict = f[0] not in left and f[-1] not in right
        novel = strict and not tags and f[:-1] not in contexts and f[1:] not in contexts
        return (1,int(strict),int(strict and n==1),int(novel))

    windows = list(map(forms,test))
    observed = [score(w) for w in windows]
    if mode=='wide' and not tags:
        for s,w,(_,hit,single,novel) in zip(test,windows,observed):
            if hit:
                source = train[w[1:-1]][0]
                ref = reference(pages,source,shift)
                examples.append(dict(shift=shift,length=len(w)-2,n_train=len(train[w[1:-1]]),
                    left_missing_anywhere=int(w[:-1] not in contexts),
                    right_missing_anywhere=int(w[1:] not in contexts),
                    same_tags=int(all(a.tags==b.tags for a,b in zip(s.segment(shift)[1:-1],
                        source.segment(shift)[1:-1]))),**reference(pages,s,shift),
                    **{'source_'+k:v for k,v in ref.items()}))
    for grouping in ['band','scan']:
        for shared in (1,2):
            strata = defaultdict(list)
            for i,(span,w) in enumerate(zip(test,windows)):
                group = span.scan if grouping=='scan' else bisect_left(BANDS,span.scan)
                cut = 1+(len(w)-2+shared)//2  # includes the outside location
                strata[group,cut,len(w),w[cut-shared:cut]].append(i)
            expected = [[0.,0.,0.,0.] for w in windows]
            movable = set()
            for (_,cut,_,_),indices in strata.items():
                # Exact mean over permutations, including the identity.
                for i in indices:
                    w = windows[i]
                    sums = [0,0,0,0]
                    for j in indices:
                        u = w[:cut]+windows[j][cut:]
                        if u[1:-1]!=w[1:-1]:
                            movable.add(i)
                        for k,v in enumerate(score(u)):
                            sums[k] += v
                    expected[i] = [v/len(indices) for v in sums]
            for metric,k in [('seen',0),('both_new',1),('single_both_new',2),('both_new_anywhere',3)]:
                if tags and k==3:
                    continue
                obs = sum(x[k] for x in observed)
                exp = sum(x[k] for x in expected)
                results.append(dict(mode=mode,tags=int(tags),shift=shift,group=grouping,shared=shared,
                    metric=metric,train=len(data)-len(test),test=len(test),scans=len(set(s.scan for s in test)),
                    can_change_interior=len(movable),observed=obs,expected=round(exp,3),
                    excess_pp=round(100*(obs-exp)/len(test),3)))


def main():
    raw = BOOK.read_bytes()
    print('readings.js sha256',hashlib.sha256(raw).hexdigest())
    pages = json.loads(raw.decode().split('=',1)[1].strip().rstrip(';'))['pages']
    data = defaultdict(list)
    contexts = set()
    for mode,s in spans(pages,contexts):
        data[mode].append(s)
    pages = {p['scan']:p for p in pages}
    results,examples = [],[]
    for mode,tags in [('wide',False),('wide',True),('recorded',False)]:
        for shift in (0,-1,1):
            evaluate(pages,data[mode],mode,tags,shift,results,examples,contexts)
    singles = [r for r in examples if r['shift']==0 and r['n_train']==1]
    def splits(field):
        return {int(s[0]) for s in field.split()}
    print('single-source hits with a common internal run break',
          sum(bool(splits(r['splits']) & splits(r['source_splits'])) for r in singles),
          'of',len(singles))
    write('scores.tsv',results)
    write('examples.tsv',examples)


if __name__=='__main__':
    main()

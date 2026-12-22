"""Optional G1 on either side of recurring sequences, using only the reading book."""
import csv
import hashlib
import json
import math
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import groupby
from pathlib import Path
from random import Random

HERE = Path(__file__).resolve().parent
BOOK = HERE.parent.parent / 'readings.js'
BLOCKS = [(3,42), (43,82), (83,120), (121,158), (159,182), (183,206)]
HELD = {n for a,b in [(37,40),(73,76),(101,104),(119,120),(131,132),
                       (145,148),(167,168),(175,176),(191,192),(199,200)]
        for n in range(a,b+1)}
PREV = ('G75','G9','G54','G63')


def write(path, fields, rows):
    with (HERE / path).open('w') as f:
        out = csv.writer(f, delimiter='\t', lineterminator='\n')
        out.writerow(fields.split())
        out.writerows(rows)


@dataclass
class Site:
    scan: int
    block: str
    left: str
    left_variant: str
    present: int
    right: str
    second: str
    tail: tuple
    exact_tail: tuple
    before: str
    after: str
    ref: tuple


def known(m):
    return m[1] != '?' and not m[4]


def location(mark):
    part = '.' + str(mark[3]) if mark[3] else ''
    aliases = ''.join('=' + str(k) for k in mark[6]) if len(mark)>6 else ''
    return str(mark[0]) + part + aliases


def sites(pages, held):
    cuts = set()
    for pg in pages:
        s = pg['scan']
        if (s in HELD) != held or not pg['lines']:
            continue
        block, = [f'{a:03}-{b:03}' for a,b in BLOCKS if a<=s<=b]
        for n,kind,runs in pg['lines']:
            if kind != 'line':
                continue
            for seg, rr in groupby(runs,key=lambda r:r[1]):
                marks, gaps = [], []
                for _,_,before,_,_,ms in rr:
                    gaps.extend([before]+['absent']*(len(ms)-1))
                    marks.extend(ms)
                for i,left in enumerate(marks[:-1]):
                    if not known(left) or left[1] not in PREV:
                        continue
                    yes = int(marks[i+1][1]=='G1')
                    j = i+1+yes
                    if j>=len(marks) or not all(map(known,marks[i+1:j+1])):
                        continue
                    near = marks[i:j+1]
                    if len({m[0] for m in near}) != len(near):
                        continue
                    for a,b in zip(near, near[1:]):
                        key = (s,a[0],b[0])
                        assert key not in cuts
                        cuts.add(key)
                    right = marks[j][1]
                    if right == 'G87':
                        assert not marks[j][2], 'Include G87 variant in exact matches'
                    second = marks[j+1][1] if (j+1<len(marks) and known(marks[j+1])) else ''
                    more = marks[j+1:j+5]
                    full = len(more)==4 and all(map(known,more))
                    tail = tuple(m[1] for m in more[1:]) if full else ()
                    exact = tuple(m[2] or m[1] for m in more) if full else ()
                    ref = ()
                    if held and (yes or right=='G87'):
                        span = marks[i:j+5] if right=='G87' else near
                        loc = ' '.join(map(location, span))
                        box = ' '.join(str(fn(m[5][k] for m in span))
                                       for k,fn in enumerate((min,min,max,max)))
                        ref = (pg['label'],n,seg,left[0],marks[i+1][0] if yes else '',
                               marks[j][0],loc,box,pg['source'],pg['yale'])
                    yield Site(s,block,left[1],left[2] or left[1],yes,right,second,
                               tail,exact,gaps[i+1],gaps[j] if yes else '',ref)


def groups(rows,key):
    by=defaultdict(list)
    for r in rows:
        by[key(r)].append(r)
    return by


def subsets(rows):
    yield 'all',rows
    for a,b in BLOCKS:
        yield f'{a:03}-{b:03}',[r for r in rows if a<=r.scan<=b]


def contrasts(rows):
    # For each comparison, keep the same scan & other side fixed.
    yield 'next_G87',rows,lambda r:r.left_variant,lambda r:r.right=='G87'
    heads = [r for r in rows if r.right=='G87' and r.second in ('G3','G54','G63')]
    yield 'next_G3',heads,lambda r:r.left_variant,lambda r:r.second=='G3'
    tail = bases(rows)
    yield 'prev_G75_exact',tail,lambda r:r.exact_tail,lambda r:r.left=='G75'
    yield 'prev_G75',tail,lambda r:r.tail,lambda r:r.left=='G75'
    for k in PREV[1:]:
        yield 'prev_G75_vs_'+k,[r for r in tail if r.left in ('G75',k)],lambda r:r.exact_tail,lambda r:r.left=='G75'


def bases(rows):
    return [r for r in rows if r.right=='G87' and r.second=='G3' and r.tail]


def ratio(n,d):
    return round(n/d,5) if d else ''


def contrast_rows(data):
    for phase,rows in data.items():
        for name,cases,match,test in contrasts(rows):
            for block,part in subsets(cases):
                observed = expected = weight = 0.
                n = ns = 0
                per_scan = Counter()
                for (scan,_),group in groups(part, lambda r:(r.scan,match(r))).items():
                    total=len(group)
                    a=sum(test(r) for r in group)
                    if a==0 or a==total:
                        continue
                    yes=sum(r.present for r in group)
                    hit=sum(test(r)*r.present for r in group)
                    n+=total
                    ns+=1
                    observed+=hit
                    expected+=a*yes/total  # mean under all within-stratum shuffles
                    weight+=a*(total-a)/total
                    per_scan[scan]+=hit-a*yes/total
                counts=Counter((test(r),r.present) for r in part)
                yield (phase,name,block,counts[True,1],counts[True,1]+counts[True,0],
                       counts[False,1],counts[False,1]+counts[False,0],n,ns,
                       int(observed),round(expected,3),ratio(observed-expected,weight),
                       sum(v>1e-8 for v in per_scan.values()),sum(v<-1e-8 for v in per_scan.values()),
                       sum(abs(v)<=1e-8 for v in per_scan.values()))


def gap_rows(data):
    for phase,rows in data.items():
        for block,part in subsets([r for r in rows if r.right=='G87']):
            for yes in (1,0):
                pairs=Counter((r.before.removesuffix('^'),r.after.removesuffix('^'))
                              for r in part if r.present==yes)
                for (left,right),count in sorted(pairs.items()):
                    yield phase,block,yes,left,right,count


def productivity(data):
    rng = Random(408)
    for phase,rows in data.items():
        for block,part in subsets(bases(rows)):
            matched=list(groups(part,lambda r:(r.scan,r.left_variant)).values())
            tally = Counter(r.tail for r in part)
            def shared(shuffle):
                seen = Counter()
                for g in matched:
                    labels = [r.present for r in g]
                    if shuffle:
                        rng.shuffle(labels)
                    seen.update(r.tail for r,p in zip(g,labels) if p)
                return sum(0 < seen[t] < n for t,n in tally.items())
            draws = sorted(shared(True) for _ in range(999))
            yield (phase,block,len(part),len(tally),sum(x>1 for x in tally.values()),
                   shared(False),round(sum(draws)/len(draws),2),draws[24],draws[974])


def transfer(train,held):
    # Predict G1 using block + left, then let each tail refine that estimate.
    counts=Counter()
    for r in train:
        for key in [(),(r.block,),(r.block,r.left),(r.block,r.left,r.tail)]:
            counts[key,r.present]+=1
    def loss(r):
        p=(counts[(),1]+1)/(len(train)+2)
        out=[]
        for key in [(r.block,),(r.block,r.left),(r.block,r.left,r.tail)]:
            p=(counts[key,1]+20*p)/(counts[key,0]+counts[key,1]+20)
            out.append(-math.log2(p if r.present else 1-p))
        return out
    for block,part in subsets(held):
        if part:
            yield block,len(part),*(ratio(sum(x),len(part)) for x in zip(*(loss(r) for r in part)))


def main():
    raw=BOOK.read_bytes()
    pages=json.loads(raw.decode().strip().removeprefix('const manuscript=').removesuffix(';'))['pages']
    data={'development': list(sites(pages,False)), 'reserve': list(sites(pages,True))}
    train,held=map(bases,data.values())
    print('readings.js sha256',hashlib.sha256(raw).hexdigest())
    write('contrasts.tsv','phase comparison scans G1_target n_target G1_other n_other matched_sites '
          'matched_strata G1_target_matched expected_matched matched_rate_difference scans_positive '
          'scans_negative scans_tied',contrast_rows(data))
    write('gaps.tsv','phase scans G1 gap_after_predecessor gap_after_G1 n',gap_rows(data))
    write('shared.tsv','phase scans sites types repeated_types shared_types shuffled_mean p025 p975',
          productivity(data))
    write('loss.tsv','scans n block_bits plus_previous_bits plus_continuation_bits',transfer(train,held))
    top=Counter(r.tail for r in train).most_common(10)
    counts=[Counter((r.tail,r.present) for r in part) for part in (train,held)]
    write('continuations.tsv','third fourth fifth dev_G1 dev_no_G1 held_G1 held_no_G1',
          [(*tail,*(c[tail,k] for c in counts for k in (1,0))) for tail,_ in top])
    write('locations.tsv','scan predecessor G1 next second gap_after_predecessor gap_after_G1 folio '
          'line fragment predecessor_ink G1_ink next_ink window_ink_parts_aliases xyxy project_path Yale',
          ((r.scan,r.left,r.present,r.right,r.second,r.before,r.after,*r.ref)
           for r in data['reserve'] if r.ref))


if __name__=='__main__':
    main()

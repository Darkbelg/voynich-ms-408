"""From analysis/reading-book run python3 -B -m evidence.cupend.ends.test"""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import log2
from pathlib import Path
from statistics import mean

from ...model import PARTS, RESERVE, book, distance, fold, rows, trans, write

OUT = Path(__file__).resolve().parent


def data(rr):
    for row in rr:
        if row.kind != 'line' or row.bad:
            continue
        for a,b,role,left,right in row.contexts():
            if role == 'wrap' and trans(row):
                kind = 'end' if row.end else 'wrap'
                px = ''
            elif role == 'line' and 20 <= (px := distance(a,b,role)) <= 150:
                kind = 'gap'
            else:
                continue
            if len(left)<3 or len(right)<3:
                continue
            if any(x.seg != a.seg for x in left[-3:]) or any(x.seg != b.seg for x in right[:3]):
                continue
            if all(x.codes for x in left[-3:]+right[:3]):
                yield kind, row.n, left[-3:][::-1], right[:3], px


def collect(records,k):
    blocks = defaultdict(lambda: defaultdict(list))
    for kind,n,left,right,px in records:
        x = tuple(m.codes for m in left[:k])
        y = tuple(m.codes for m in right[:k])
        blocks[x[0],y[0]][kind].append((x,y,n,left[:k][::-1],right[:k],px))
    return blocks


def keys(x,y):
    yield 'left', x[0], x
    yield 'right', y[0], y
    yield 'joint', (x[0],y[0]), (x,y)


def train(scans):
    freq = Counter()
    seen = defaultdict(set)
    for scan,blocks in scans.items():
        for group in blocks.values():
            for kind in ('end','wrap'):
                for x,y,*_ in group[kind]:
                    freq[kind] += 1
                    seen[kind,x,y].add(scan)
                    for side,edge,key in keys(x,y):
                        freq[kind,side,edge] += 1
                        freq[kind,side,edge,key] += 1
    return freq,seen


def scores(f,x,y):
    score = {}
    for side,edge,key in keys(x,y):
        ne,nw = (f[c,side,edge] for c in ('end','wrap'))
        e,w = (f[c,side,edge,key] for c in ('end','wrap'))
        if e+w:
            prior = 10*(e+w)/(ne+nw)
            score[side] = log2((e+prior)/(ne+10) / ((w+prior)/(nw+10)))
        else:
            score[side] = 0.
    score['sum'] = score['left']+score['right']
    return score


def vote(diff):
    return .5 if abs(diff)<1.e-10 else int(diff>0)


def locate(record):
    x,y,n,left,right,px = record
    def box(ms):
        return ','.join(str(fn(m.box[j] for m in ms)) for j,fn in enumerate((min,min,max,max)))
    return dict(row=n,px=px,ink=left[-1].ink,next_ink=right[0].ink,
                left_ids=','.join(str(m.ink) for m in left),left_box=box(left),
                right_ids=','.join(str(m.ink) for m in right),right_box=box(right))


def study(meta,blocks,f,seen,details):
    rankings = []
    swaps = defaultdict(Counter)
    n = Counter()
    for group in blocks.values():
        for end,wrap in product(group['end'],group['wrap']):
            a,b = (scores(f,*r[:2]) for r in (end,wrap))
            votes = {key:vote(a[key]-b[key]) for key in a}
            rankings.append(votes)
            details['matches'].append(dict(meta,**{'end_'+k:v for k,v in locate(end).items()},
                                            **{'wrap_'+k:v for k,v in locate(wrap).items()},**votes))
        for kind in ('end','wrap','gap'):
            pool = group[kind]
            for source in (('end','wrap') if kind=='gap' else (kind,)):
                c = swaps[kind,source]
                c['sites'] += len(pool)
                for (x,y,*_), (u,v,*_) in combinations(pool,2):
                    if x==u or y==v:
                        continue
                    def weight(l,r):
                        return 1+f[source,'joint',(l[0],r[0]),(l,r)]
                    diff = weight(x,y)*weight(u,v)-weight(x,v)*weight(u,y)
                    c['pairs'] += 1
                    c['wins' if diff>0 else 'losses' if diff<0 else 'ties'] += 1
        gaps = group['gap']
        for rec in gaps:
            x,y = rec[:2]
            n['gaps'] += 1
            def hit(z):
                e,w = (f[t,'joint',(x[0],z[0]),(x,z)] for t in ('end','wrap'))
                strong = len(seen.get(('end',x,z),()))>=2 and e*f['wrap']>2*w*f['end']
                return int(e>0),int(strong)
            actual = hit(y)
            alternatives = [hit(other[1]) for other in gaps]
            for j,name in enumerate(('any','specific')):
                n[name] += actual[j]
                n['expected_'+name] += sum(t[j] for t in alternatives)/len(gaps)
                n['variable_'+name] += int(any(t[j]!=actual[j] for t in alternatives))
            if actual[0]:
                details['gaps'].append(dict(meta,**locate(rec),specific=actual[1],
                    end_matches=f['end','joint',(x[0],y[0]),(x,y)],
                    wrap_matches=f['wrap','joint',(x[0],y[0]),(x,y)],
                    train_ends=f['end'],train_wraps=f['wrap'],
                    end_scans=','.join(map(str,sorted(seen['end',x,y]))),
                    possible_openings=len(gaps),any_matches=sum(t[0] for t in alternatives),
                    specific_matches=sum(t[1] for t in alternatives)))
    if rankings:
        details['rank'].append(dict(meta,pairs=len(rankings),
            **{k:mean(r[k] for r in rankings) for k in rankings[0]}))
    for (kind,source),c in swaps.items():
        if c['sites']:
            details['swaps'].append(dict(meta,kind=kind,training=source,
                **{key:c[key] for key in ('sites','pairs','wins','losses','ties')}))
    if n['gaps']:
        details['inside'].append(dict(meta,**n))


def summarize(details):
    for name in ('rank','swaps','inside'):
        sets = defaultdict(list)
        for t in details[name]:
            keys = ('split','length','kind','training') if name=='swaps' else ('split','length')
            sets[tuple(t[k] for k in keys)].append(t)
        result = []
        for key,rr in sets.items():
            summary = dict(zip(keys,key))
            summary['scans'] = len(rr)
            for k in rr[0]:
                if k in keys or k=='scan':
                    continue
                op = mean if name=='rank' and k!='pairs' else sum
                summary[k]=round(op(t[k] for t in rr),6)
            if name=='swaps':
                summary['active_scans'] = sum(t['pairs']>0 for t in rr)
                summary['wins_by_scan'] = sum(t['wins']>t['losses'] for t in rr)
                summary['losses_by_scan'] = sum(t['wins']<t['losses'] for t in rr)
            result.append(summary)
        write(OUT/(name+'.tsv'),result)


def main():
    sample = {s:list(data(rr)) for s,rr in rows(book()).items() if s not in PARTS|{129,130}}
    details = defaultdict(list)
    for k in (2,3):
        scans = {s:collect(rr,k) for s,rr in sample.items()}
        for band in (1,2,3,4,5,6,0):
            freq,seen = train({s:v for s,v in scans.items() if s not in RESERVE and fold(s)!=band})
            for s,blocks in scans.items():
                if fold(s)==band:
                    meta = dict(split='development' if band else 'reserve',length=k,scan=s)
                    study(meta,blocks,freq,seen,details)
    summarize(details)
    for name,rr in details.items():
        write(OUT/(name+'-cases.tsv'),rr)


if __name__=='__main__':
    main()

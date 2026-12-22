"""From analysis/reading-book run python3 -B -m evidence.pocketalt.test."""
from collections import Counter
from itertools import groupby
from statistics import mean
from ..model import HERE, PARTS, RESERVE, book, rows, distance, fold, write

OUT = HERE / 'pocketalt'
KEY = tuple((n,) for n in (1, 87, 3, 296, 296, 64))
SKIP = RESERVE | PARTS | {129, 130, 140, 152}

def code(t):
    if not t: return ''
    return ' '.join(map(str, t.codes)) or '?'

def records():
    pages = {p['scan']:p for p in book() if p['scan'] not in SKIP}
    for s, rr in rows(pages.values()).items():
        p = pages[s]
        for r in rr:
            if r.bad or r.kind != 'line':
                continue
            for _, group in groupby(r.sites, key=lambda a:a.seg):
                g = list(group)
                def at(i):
                    return g[i] if 0 <= i < len(g) else None
                def gap(i):
                    return distance(g[i], g[i+1], 'line') if 0 <= i < len(g)-1 else None
                for i, t in enumerate(g):
                    if t.codes != (64,): continue
                    size = 1
                    while size < 6 and i >= size and g[i-size].codes == KEY[-1-size]:
                        size += 1
                    j = i-size+1
                    u, v = at(i+1), at(i+2)
                    a, b = gap(i), gap(i+1)
                    if a is None: kind = 'edge'
                    elif a >= 20: kind = 'before'
                    elif b is None: kind = 'right edge'
                    elif b >= 20: kind = 'after'
                    else: kind = 'neither'
                    window = g[j:i+4]
                    box = [fn(x.box[k] for x in window) for k,fn in enumerate([min,min,max,max])]
                    yield dict(scan=s, folio=p['label'], line=r.n, matched=size, first=g[j].ink,
                               variants='|'.join(t.ms[0][2] for t in g[j:i+1]),
                               last64=t.ink, next_id=u.ink if u else '', following_id=v.ink if v else '',
                               third_id=at(i+3).ink if at(i+3) else '',
                               next_code=code(u), following_code=code(v), third_code=code(at(i+3)),
                               left=gap(j-1), inside=max(map(gap,range(j,i)), default=None),
                               before=a, after=b, further=gap(i+2), kind=kind,
                               box=' '.join(map(str,box)),
                               local=str(HERE.parents[2]/p['source']), yale=p['yale'])

def strict(x):
    return x['kind']=='after' and -25<=x['before']<=6 and x['after']<=150

def analyse(data):
    six = [x for x in data if x['matched']==6]
    write(OUT/'sites.tsv', six)
    for k in sorted({x['next_code'] for x in six}):
        rows_k = [x for x in six if x['next_code']==k]
        print(k or 'edge',len(rows_k),dict(Counter(x['kind'] for x in rows_k)))
    print('full',len(six),'wide inside',sum(x['inside']>=20 for x in six))
    for variant, group in groupby(sorted(six,key=lambda x:x['variants']),key=lambda x:x['variants']):
        print(variant,dict(Counter(x['next_code'] for x in group)))
    # Predict an adjacent assigned site, ignoring all gap and layout evidence.
    known = [x for x in data if x['next_code'] not in ('','?')]
    yes = lambda x:x['next_code']=='75'
    target = [x for x in known if x['matched']==6]
    print('target by fold, total, G75',[(f,len(z),sum(map(yes,z))) for f in range(1,7)
         if (z:=[x for x in target if fold(x['scan'])==f])])
    print('length known G75 correct-on-full Brier-on-full | close then wide by ending')
    for m in range(1,7):
        group = [x for x in known if x['matched']>=m]
        rate = {}
        for f in range(1,7):
            train = [x for x in group if fold(x['scan'])!=f]
            rate[f] = (sum(map(yes,train))+1)/(len(train)+2)
        errors = [rate[fold(x['scan'])]-yes(x) for x in target]
        close = [x for x in group if strict(x)]
        print(m,len(group),sum(map(yes,group)),sum(abs(e)<.5 for e in errors),
              round(mean(e*e for e in errors),5),dict(Counter(x['next_code'] for x in close)))
    print('six with strict ending and wide left',dict(Counter(
        x['next_code'] for x in close if x['left'] is not None and 20<=x['left']<=150)))
    print('six wide then close',dict(Counter(x['next_code'] for x in target
        if x['kind']=='before' and -25<=x['after']<=6)))
    print('wide before G75 after at least two matching locations')
    for x in known:
        if x['matched']>=2 and yes(x) and x['kind']=='before': print(x)
    print('non-G75 strict ends for suffix length >= 4')
    for x in close4(data):
        print(x['scan'],x['line'],x['first'],x['last64'],x['next_code'],x['before'],x['after'])
    write(OUT/'analogues.tsv',list(close4(data)))

def close4(data):
    for x in data:
        if x['matched']>=4 and x['next_code'] not in ('75','?') and strict(x):
            yield x

if __name__ == '__main__':
    analyse(list(records()))

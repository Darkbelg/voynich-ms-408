"""From analysis/reading-book run python3 -B -m evidence.clearance.test [--reserve]."""
import sys
from collections import defaultdict
from statistics import median, mean
from types import SimpleNamespace
from ..model import HERE, PARTS, RESERVE, book, rows, table, write

OUT = HERE / 'clearance'
FAMILIES = {'G7/G3': (7,3), 'G6/G4': (6,4)}
FAMILIES['both'] = FAMILIES['G7/G3'] + FAMILIES['G6/G4']


def measure(upper, lower, x):
    """No y coordinates from the row being scored."""
    right = max(a.box[2] for a in upper.sites)
    def overlap(lo, hi):
        return [a for a in upper.sites if a.box[0] < hi and lo < a.box[2]]
    zone = 'beyond' if right <= x else 'edge'
    if right >= x+100 and overlap(x,x+50) and overlap(x+50,x+100):
        zone = 'under'
    near = sorted((abs((a.box[0]+a.box[2])/2-x-50), a.ink, a.box[3]) for a in lower.sites)
    below = [(ink,y) for dx,ink,y in near[:5] if dx <= 160]
    lowest = max(((a.box[3],a.ink) for a in overlap(x,x+100)), default=('',''))
    base = median(y for ink,y in below) if len(below) >= 3 else ''
    span = base-lowest[0] if zone == 'under' and base != '' else None
    return dict(x=x, prior_end=right, zone=zone, ceiling=lowest[0], ceiling_ink=lowest[1],
                below=base, below_inks=','.join(str(ink) for ink,y in below), span=span)


def extract(reserve):
    stars = {(int(t['scan']), int(t['next_row'])): (int(t['star_next']),int(t['next_ink']))
             for t in table(HERE.parents[1]/'sentences/endings.tsv')
             if t['sample'] != 'pilot' and t['clear_match'] == '1'}
    pages = {p['scan']:p for p in book() if p['scan'] not in PARTS|{129,130}
             and (p['scan'] in RESERVE) == reserve}
    for scan, rr in rows(pages.values()).items():
        for u,r,l in zip(rr,rr[1:],rr[2:]):
            if u.next is not r or r.next is not l:
                continue
            layout = None if u.unsure or u.bad or r.bad or l.bad else int(u.end)
            star, initial = stars.get((scan,r.n), (None,None))
            if initial is not None:
                assert r.sites[0].ink == initial
            if layout is None and star is None:
                continue
            for i in range(5,len(r.sites)-1):
                prev,a,b = r.sites[i-1:i+2]
                if not (prev.seg == a.seg == b.seg and len(a.codes)==1 and a.first in FAMILIES['both']):
                    continue
                prior = [p.ink for p in r.sites[:i] if p.codes == a.codes]
                one = 7 if a.first in (7,3) else 6
                earlier = [p.ink for p in r.sites[:i] if p.codes == (one,)]
                site = dict(scan=scan, folio=pages[scan]['label'], row=r.n, pos=i+1,
                            ink=a.ink, box=','.join(map(str,a.box)), group=a.first, variant=a.ms[0][2],
                            previous=','.join(map(str,prev.codes)), previous_same=prior[-1] if prior else '',
                            layout=layout, star=star, earlier_one=earlier[-1] if earlier else '')
                m = measure(u,l,a.box[0])
                n = measure(u,l,prev.box[2])
                yield dict(**site, **m, **{'adj_'+k:v for k,v in n.items() if k != 'prior_end'})


def grouped(points, fields):
    groups = defaultdict(list)
    for p in points:
        groups[tuple(getattr(p,k) for k in fields)].append(p)
    return groups.values()


def counts(points, label):
    def one(p):
        return p.group in (7,6)
    for y in [1,0]:
        rows = [p for p in points if p.y == y]
        for zone in ['all','beyond','edge','under','measured']:
            part = [p for p in rows if zone in ['all',p.zone] or zone=='measured' and p.room is not None]
            hits = [p for p in part if one(p)]
            yield dict(**label, opening=y, zone=zone, sites=len(part), one=len(hits),
                       repeats=sum(bool(p.previous_same) for p in hits),
                       rows=len({(p.scan,p.row) for p in hits}), scans=len({p.scan for p in hits}))


def within(points, label):
    def by_row(data, kind, limit):
        for row in grouped(data,['scan','row']):
            pairs = []
            for p in row:
                if p.group not in (7,6):
                    continue
                for q in row:
                    if q.group != {7:3,6:4}[p.group] or limit and abs(p.pos-q.pos)>limit:
                        continue
                    if kind=='beyond':
                        d = int(p.zone=='beyond') - int(q.zone=='beyond')
                    elif p.room is not None and q.room is not None:
                        d = p.room - q.room
                    else:
                        continue
                    pairs.append((p.scan, d, p.ink, q.ink))
            if pairs:
                yield pairs
    for kind in ['beyond','span']:
        for limit in [0,10]:
            for y in [1,0]:
                data = [p for p in points if p.y==y]
                rs = list(by_row(data,kind,limit))
                pp = [t for r in rs for t in r]
                score = mean(mean(.5 if d==0 else float(d>0) for _,d,_,_ in r) for r in rs) if rs else None
                yield dict(**label, opening=y, measure=kind, max_distance=limit or 'all',
                           scans=len({s for s,*_ in pp}), rows=len(rs), pairs=len(pp),
                           more=sum(d>0 for _,d,*_ in pp), same=sum(d==0 for _,d,*_ in pp),
                           less=sum(d<0 for _,d,*_ in pp), equal_row_score=round(score,4) if rs else '')


def match(points, strict):
    for pg in grouped([p for p in points if p.room is not None],['scan','crossed']):
        candidates = []
        for a in pg:
            if not a.y:
                continue
            for b in pg:
                if b.y or strict and (not a.previous or a.previous!=b.previous):
                    continue
                dy,dx,di=abs(a.room-b.room),abs(a.x-b.x),abs(a.pos-b.pos)
                if dy<=15 and dx<=100 and di<=5:
                    candidates.append((dy,dx,di,a.ink,b.ink,a,b))
        used = set()
        for *_,a,b in sorted(candidates):
            if a.ink in used or b.ink in used:
                continue
            used.update([a.ink,b.ink])
            yield a,b


def between(pairs, label):
    yes = [(a,b) for a,b in pairs if a.group in (7,6)]
    no = [(a,b) for a,b in pairs if b.group in (7,6)]
    return dict(**label, pairs=len(pairs), opening=len(yes), other=len(no),
                opening_only=sum(a.group!=b.group for a,b in yes),
                other_only=sum(a.group!=b.group for a,b in no),
                opening_repeats=sum(bool(a.previous_same) for a,b in yes),
                other_repeats=sum(bool(b.previous_same) for a,b in no),
                opening_rows=len({(a.scan,a.row) for a,b in yes}), opening_scans=len({a.scan for a,b in yes}),
                other_rows=len({(b.scan,b.row) for a,b in no}), other_scans=len({b.scan for a,b in no}))


def followup(points, label):
    """Exploratory. Retain the same matching rules separately after and before an earlier one-shaft form."""
    for earlier in [1,0]:
        eligible = [p for p in points if bool(p.earlier_one)==earlier and p.room is not None]
        pairs = list(match(eligible,False))
        opens = [p for p in eligible if p.y]
        ordinary = [p for p in eligible if not p.y]
        yield dict(**label, earlier_one=earlier, opening_n=len(opens), opening_hits=sum(p.group in (7,6) for p in opens),
                   other_n=len(ordinary), other_hits=sum(p.group in (7,6) for p in ordinary),
                   **between(pairs,{}))


def main(reserve):
    results = defaultdict(list)
    data = list(extract(reserve))
    assert len({(d['scan'],d['ink']) for d in data})==len(data)
    for source in ['layout','star']:
        for probe in ['target','previous']:
            points = []
            for d in data:
                if d[source] is None:
                    continue
                p = SimpleNamespace(**d)
                p.y = d[source]
                p.crossed = p.group in (4,6)
                if probe=='previous':
                    p.zone, p.x, p.span = p.adj_zone, p.adj_x, p.adj_span
                p.room = p.span
                points.append(p)
            for family,groups in FAMILIES.items():
                label = dict(source=source,probe=probe,family=family)
                part = [p for p in points if p.group in groups]
                results['counts'].extend(counts(part,label))
                results['followup'].extend(followup(part,label))
                results['within'].extend(within(part,label))
                for strict in [False,True]:
                    pairs = list(match(part,strict))
                    setting = dict(**label, exact_preceding=int(strict))
                    results['between'].append(between(pairs, setting))
                    if family=='both':
                        continue
                    for a,b in pairs:
                        results['pairs'].append(dict(**setting, scan=a.scan, opening=a.ink, other=b.ink,
                            opening_group=a.group, other_group=b.group, opening_span=a.room, other_span=b.room,
                            opening_x=a.x, other_x=b.x, opening_position=a.pos, other_position=b.pos))
    results['sites'] = data
    for name,entries in results.items():
        write(OUT/(('reserve' if reserve else 'development')+'-'+name+'.tsv'),entries)


if __name__=='__main__':
    main('--reserve' in sys.argv)

"""Run python3 -B -m evidence.rimcheck.count from analysis/reading-book."""
from collections import defaultdict
from hashlib import sha256
from itertools import groupby
from statistics import median

from ..model import HERE, PARTS, book, rows, table, write

OUT = HERE / 'rimcheck'
ROOT = HERE.parents[2]
PAIR = ((75,), (64,))
TARGET = PAIR + ((75,),)
EXCLUDE = PARTS | {129, 130}
MEASURES = ['box', 'optical']
POSITIONS = ['inside', 'row', 'fragment', 'turn']
BINS = ['close', 'middle', 'wide']


def group_string(t):
    return ' '.join(map(str, t))


def bucket(d):
    return 'close' if d <= 6 else 'wide' if d >= 20 else 'middle'


def span(a, b):
    return b.box[0] - a.box[2]


def collect():
    pages = {p['scan']: p for p in book() if p['scan'] not in EXCLUDE}
    optical = {(int(t['scan']), int(t['left'])): t for t in table(HERE/'legroom/sites.tsv')}
    assert len(optical) == 1222
    pairs, windows = [], []
    for s, rr in rows(pages.values()).items():
        p = pages[s]
        for r in rr:
            if r.kind != 'line' or r.bad or r.n in p.get('detachedRows', []):
                continue
            turn = bool(r.next and not (r.unsure or r.end or r.next.bad)
                        and r.next.n not in p.get('detachedRows', []))
            offset = 0
            for seg, block in groupby(r.sites, key=lambda a: a.seg):
                ss = list(block)
                offset += len(ss)
                edge = 'row' if ss[-1] is r.sites[-1] else 'fragment'
                for i, (a, b) in enumerate(zip(ss, ss[1:])):
                    if not a.codes or not b.codes:
                        continue
                    z = ss[i-1] if i else None
                    c = ss[i+2] if i+2 < len(ss) else None
                    previous = z.codes if z else ()
                    following = c.codes if c else ()
                    pos = edge if c is ss[-1] else 'inside' if c else 'no-third'
                    pre = span(z, a) if previous else None
                    first = span(a, b)
                    last = span(b, c) if following else None
                    opt = None
                    if (a.codes, b.codes) == PAIR:
                        t = optical.pop((s, a.ink))
                        assert (r.n, seg, b.ink, first) == tuple(int(t[k]) for k in ('row','segment','right','box_gap'))
                        assert all(t[k] == group_string(v.box) for k,v in [('left_box',a), ('right_box',b)])
                        if t['status'] == 'stable':
                            opt = int(t['optical'])
                        pairs.append(dict(
                            **t, prev_ink=z.ink if z else '', prev=group_string(previous),
                            prev_box=group_string(z.box) if z else '', prev_gap=pre,
                            third_ink=c.ink if c else '', third=group_string(following),
                            third_box=group_string(c.box) if c else '', last_gap=last,
                            result=int(following == (75,)) if following else None,
                            sites_after_third=len(ss)-i-3 if c else None, position=pos,
                            segment_end=edge, row_reason=r.sites[-1].reason,
                            turn=int(pos == 'row' and turn),
                            next_segment_ink=r.sites[offset].ink if pos == 'fragment' else None,
                            next_segment_box=group_string(r.sites[offset].box) if pos == 'fragment' else '',
                            box_bin=bucket(first), optical_bin=bucket(opt) if opt is not None else '',
                            local=str(ROOT/p['source']), yale=p['yale']))
                    if following:
                        windows.append((s, (a.codes, b.codes, following), previous, pos,
                                        a.ink, pre, first, last, opt))
    assert not optical
    return pairs, windows


def select(pairs, measure, pos):
    return [t for t in pairs if t['result'] is not None and
            (pos == 'all' or t['position'] == pos or (pos == 'turn' and t['turn'])) and t[measure+'_bin']]


def ids(group):
    return ' '.join(str(t['left']) for t in group)


def comparisons(pairs):
    counts, matches = [], []
    for measure in MEASURES:
        for pos in ['all'] + POSITIONS:
            sample = select(pairs, measure, pos)
            for k in BINS:
                block = [t for t in sample if t[measure+'_bin'] == k]
                counts.append(dict(measure=measure, position=pos, gap=k,
                    scans=len({t['scan'] for t in block}), known=len(block),
                    triples=sum(t['result'] for t in block)))
            for context in (False, True):
                groups = defaultdict(list)
                for t in sample:
                    if context and not t['prev']:
                        continue
                    groups[t['scan'], t['prev'] if context else ''].append(t)
                for k in ('close', 'middle'):
                    for (scan, prev), group in groups.items():
                        left, right = [[t for t in group if t[measure+'_bin'] == b] for b in (k,'wide')]
                        if not left or not right:
                            continue
                        x, y = [sum(t['result'] for t in a) for a in (left,right)]
                        matches.append(dict(measure=measure, position=pos, gap=k, scan=scan, prev=prev,
                            n=len(left), triples=x, wide=len(right), wide_triples=y,
                            difference=x/len(left)-y/len(right), ids=ids(left), wide_ids=ids(right)))
    write(OUT/'counts.tsv', counts)
    write(OUT/'matches.tsv', matches)


def kind(abc):
    if abc == TARGET:
        return 'target'
    if abc[:2] == PAIR:
        return 'pair-other'
    if abc[1:] == TARGET[1:]:
        return 'other-64-75'
    if abc[2] == (75,):
        return 'other-75'
    return 'rest'


def compression(windows):
    # Test the gap before the triple only if that site's identity matches too.
    details = []
    for context in (False, True):
        for measure in MEASURES:
            groups = defaultdict(lambda: defaultdict(list))
            for s, abc, previous, pos, ink, pre, ab, bc, opt in windows:
                if context and not previous:
                    continue
                if measure == 'optical' and opt is None:
                    continue
                groups[s, abc, previous if context else ()][pos].append(
                    (ink, pre, opt if measure == 'optical' else ab, bc))
            for (s, abc, previous), block in groups.items():
                inside = block.get('inside')
                if not inside:
                    continue
                for pos in ('row', 'fragment'):
                    edge = block.get(pos)
                    if not edge:
                        continue
                    def delta(j):
                        return median(v[j] for v in edge) - median(v[j] for v in inside)
                    details.append(dict(measure=measure, position=pos, kind=kind(abc),
                        scan=s, prev=group_string(previous), triple='|'.join(map(group_string,abc)),
                        earlier=delta(1) if context else None, first=delta(2), last=delta(3),
                        edge=len(edge), inside=len(inside),
                        edge_ids=' '.join(str(v[0]) for v in edge),
                        inside_ids=' '.join(str(v[0]) for v in inside)))
    write(OUT/'repeats.tsv', details)
    groups = defaultdict(list)
    for t in details:
        groups[t['measure'], t['position'], t['kind'], int(bool(t['prev']))].append(t)
    summary = []
    for (m,pos,family,prev), group in sorted(groups.items()):
        rec = dict(measure=m, position=pos, kind=family, same_preceding=prev,
                   scans=len({t['scan'] for t in group}), groups=len(group),
                   edge=sum(t['edge'] for t in group), inside=sum(t['inside'] for t in group))
        for field in ('earlier','first','last'):
            val = [t[field] for t in group if t[field] is not None]
            rec[field+'_median'] = median(val) if val else None
            rec[field+'_shorter'] = sum(x < 0 for x in val) if val else None
            rec[field+'_longer'] = sum(x > 0 for x in val) if val else None
        summary.append(rec)
    write(OUT/'compression.tsv', summary)


def main():
    inputs = [HERE.parent/'readings.js', HERE/'model.py', HERE/'legroom/sites.tsv']
    checksums = [dict(file=str(p), sha256=sha256(p.read_bytes()).hexdigest()) for p in inputs]
    assert checksums[0]['sha256'] == '91c6d7485c0a68b8996370273940dbf0b2f7e46238cacad51e55a3039ee28130'
    pairs, windows = collect()
    write(OUT/'inputs.tsv', checksums)
    write(OUT/'pairs.tsv', pairs)
    comparisons(pairs)
    compression(windows)


if __name__ == '__main__':
    main()

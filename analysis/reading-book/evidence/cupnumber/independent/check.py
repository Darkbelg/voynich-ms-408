"""Recount adjacent sequences and calculate exact within-scan exchange distributions."""
import json
import sys
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import groupby, pairwise
from math import comb
from pathlib import Path
from typing import NamedTuple

OUT = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(OUT.parents[1]))
import model


class Hit(NamedTuple):
    scan: int
    row: int
    segment: int
    start: int  # zero based within row
    stop: int   # exclusive
    ink: int
    g1: int
    k: int


def find():
    pages = model.book()
    source = {p['scan']: p for p in pages}
    sites, hits = [], []
    patterns = {tuple([87, 3] + [296]*k + [64, 75]): k for k in range(5)}
    for scan, rows in model.rows(pages).items():
        if not 3 <= scan <= 206 or scan in model.PARTS | {129, 130}:
            continue
        page = source[scan]
        for row in rows:
            if row.kind != 'line' or row.bad:
                continue
            codes = [x.first if len(x.codes) == 1 else None for x in row.sites]
            for i, code in enumerate(codes):
                if code != 87:
                    continue
                seg = row.sites[i].seg
                prefix = int(i > 0 and codes[i-1] == 1 and row.sites[i-1].seg == seg)
                for pattern, k in patterns.items():
                    stop = i + len(pattern)
                    if tuple(codes[i:stop]) != pattern:
                        continue
                    part = row.sites[i-prefix:stop]
                    if any(x.seg != seg for x in part):
                        continue
                    hit = Hit(scan, row.n, seg, i-prefix, stop, part[0].ink, prefix, k)
                    hits.append(hit)
                    # Preserve original IDs, alternate IDs, parts, variants and boxes.
                    sites.append(dict(**hit._asdict(), reserve=int(scan in model.RESERVE),
                                      folio=page['label'], source=page['source'], yale=page['yale'],
                                      site_records=json.dumps([x.ms[0] for x in part], separators=(',', ':'))))
    assert len({(h.scan, h.ink) for h in hits}) == len(hits)
    model.write(OUT/'hits.tsv', sites)
    return hits


def adjacent(hits):
    edges = []
    position = 0
    for a, b in pairwise(hits):
        if a[:3] == b[:3] and a.stop == b.start:
            position += 1
            edges.append((a, b, position))
        else:
            position = 0
    return edges


def exchanges(block, nodes):
    """Integer histogram of repeat counts, counting each distinct label allocation once."""
    if nodes:
        # Keep each physical occurrence once, including a shared middle occurrence.
        visits = []
        last = None
        for a, b, _ in block:
            if a != last:
                visits.append((a.k, None))
            visits.append((b.k, 'previous'))
            last = b
    else:
        visits = [(b.k, a.k) for a, b, _ in block]
    counts = Counter(k for k, _ in visits)
    labels = sorted(counts)
    # state = labels remaining, last assigned label, number of repeats
    states = Counter({(tuple(counts[k] for k in labels), None, 0): 1})
    for _, target in visits:
        step = Counter()
        for (left, last, score), weight in states.items():
            first = last if target == 'previous' else target
            for j, k in enumerate(labels):
                if left[j]:
                    after = left[:j] + (left[j] - 1,) + left[j+1:]
                    step[after, k if nodes else None, score + (first == k)] += weight
        states = step
    hist = Counter()
    for (_, _, score), weight in states.items():
        hist[score] += weight
    total, n = 1, len(visits)
    for count in counts.values():
        total *= comb(n, count)
        n -= count
    assert sum(hist.values()) == total
    return hist


def test(edges, control, nodes=False):
    blocks = defaultdict(list)
    for a, b, pos in edges:
        key = (a.scan,)
        if 'prefix' in control:
            key += (a.g1, b.g1)
        if 'local' in control:
            key += ((a.row-1)//10,)
        blocks[key].append((a, b, pos))
    histogram = Counter({0: 1})
    variable = 0
    for block in blocks.values():
        possibilities = exchanges(block, nodes)
        if len(possibilities) > 1:
            variable += len(block)
        new = Counter()
        for u, nu in histogram.items():
            for v, nv in possibilities.items():
                new[u+v] += nu*nv
        histogram = new
    n = sum(histogram.values())
    observed = sum(a.k == b.k for a,b,_ in edges)
    assert histogram[observed] > 0
    expectation = sum(x*y for x,y in histogram.items())/n
    def quantile(p):
        return next(v for v in sorted(histogram) if sum(y for x,y in histogram.items() if x<=v)*40 >= p*n)
    return dict(control=control, pairs=len(edges), scans=len({a.scan for a,_,_ in edges}),
                variable_block_pairs=variable, same=observed, expected=round(expectation,4),
                excess_pp=round(100*(observed-expectation)/len(edges),3),
                null025=quantile(1), null975=quantile(39),
                p_ge=round(sum(y for x,y in histogram.items() if x>=observed)/n,6),
                p_le=round(sum(y for x,y in histogram.items() if x<=observed)/n,6))


def main():
    for path in (model.HERE.parent/'readings.js', model.HERE/'model.py'):
        print(path.name, sha256(path.read_bytes()).hexdigest())
    hits = find()
    totals, pairs, tests = [], [], []
    for mode in ('strict', 'pooled'):
        data = [h for h in hits if mode == 'pooled' or h.g1]
        edges = adjacent(data)
        for a,b,pos in edges:
            pairs.append(dict(mode=mode, scan=a.scan, row=a.row, segment=a.segment,
                              reserve=int(a.scan in model.RESERVE), chain_edge=pos,
                              ink1=a.ink, ink2=b.ink, g1_first=a.g1, g1_second=b.g1, k1=a.k, k2=b.k))
        for sample in ('all', 'development', 'reserve'):
            def keep(scan):
                return sample == 'all' or (sample == 'reserve') == (scan in model.RESERVE)
            prefix = dict(mode=mode, sample=sample)
            subset = [e for e in edges if keep(e[0].scan)]
            counts = Counter(h.k for h in data if keep(h.scan))
            cross = Counter((a.k,b.k) for a,b,_ in subset)
            assert all(i in (1,2,3) and j in (1,2) for i,j in cross)
            totals.append(dict(**prefix, hits=sum(counts.values()),
                          **{f'k{k}':counts[k] for k in range(5)}, pairs=len(subset),
                          **{f'k{i}_to_{j}':cross[i,j] for i in (1,2,3) for j in (1,2)},
                          same=cross[1,1]+cross[2,2], always1=sum(b.k==1 for _,b,_ in subset),
                          always2=sum(b.k==2 for _,b,_ in subset)))
            disjoint = [e for e in subset if e[2] % 2]
            assert len({h for a,b,_ in disjoint for h in (a,b)}) == 2*len(disjoint)
            for name, selected in [('scan', subset), ('local', subset), ('nodes', subset), ('disjoint', disjoint),
                                   ('disjoint_local', disjoint), ('first', [e for e in subset if e[2]==1])]:
                tests.append(dict(**prefix, **test(selected, name, name=='nodes')))
            if mode == 'pooled':
                for name, selected in [('prefix', subset), ('disjoint_prefix', disjoint),
                                       ('disjoint_prefix_local', disjoint)]:
                    tests.append(dict(**prefix, **test(selected, name)))
    for name, data in [('pairs', pairs), ('totals', totals), ('tests', tests)]:
        model.write(OUT/f'{name}.tsv', data)


if __name__ == '__main__':
    main()

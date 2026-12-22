"""Recount isolated halves from the published reading book, pooling tip tags."""
import csv
import json
import gzip
from collections import defaultdict
from dataclasses import dataclass
from itertools import combinations, groupby, pairwise
from math import hypot
from pathlib import Path

HERE = Path(__file__).resolve().parent
PARTS = {128, 132, 156, 164, 165, 171, 179, 181}  # evidence/model.py


@dataclass
class Site:
    ink: int
    part: int
    codes: tuple
    box: tuple
    seg: int
    recorded: str
    previous: str
    trial: str
    grade: str


def rows():
    raw = gzip.decompress((HERE.parents[1] / 'arms/before.js.gz').read_bytes()).decode()
    pages = json.loads(raw.removeprefix('const manuscript=').rstrip(';\n'))['pages']
    for page in pages:
        scan = page['scan']
        if scan in PARTS:
            continue
        divisions = iter(page['divisions'])
        trial = iter(page['evidence'])
        for number, kind, runs in page['lines']:
            sites = []
            for run, seg, before, after, join, marks in runs:
                for ink, entries in groupby(marks, key=lambda mark: mark[0]):
                    parts = list(entries)
                    codes = tuple(item[1] for item in parts)
                    if '?' in codes or any(item[4] for item in parts):
                        codes = ()
                    box = tuple(f(coord) for f, coord in zip((min, min, max, max),
                                zip(*(item[5] for item in parts)), strict=True))
                    action, grade, _ = [next(trial) for _ in parts][-1]
                    sites.append(Site(ink, parts[-1][3], codes, box, seg, '', '', action, grade))
                sites[-1].recorded = after.rstrip('^')
                sites[-1].previous = next(divisions)
            assert len(sites) == len({s.ink for s in sites})
            if kind == 'label':
                assert len({s.seg for s in sites}) == 1
                if all(site.codes for site in sites):
                    yield scan, page['label'], number, kind, sites
            if kind == 'line' and not any(s.previous == 'inside' for s in sites):
                for _, fragment in groupby(sites, key=lambda s: s.seg):
                    yield scan, page['label'], number, kind, list(fragment)
        assert next(divisions, None) is None and next(trial, None) is None


def spans(sites):
    """Two successive wide intervals enclose one potential text piece."""
    gaps = [b.box[0] - a.box[2] for a, b in pairwise(sites)]
    edges = [i for i, d in enumerate(gaps, 1) if 20 <= d <= 150]
    for i, j in pairwise(edges):
        if 2 <= j-i <= 8 and min(gaps[i:j-1]) >= -25 and max(gaps[i:j-1]) <= 19:
            if all(s.codes for s in sites[i-1:j+1]):
                yield i, j


def index():
    targets = []
    labels, text = defaultdict(list), defaultdict(list)
    for scan, folio, row, kind, sites in rows():
        key = tuple(s.codes for s in sites)
        if kind == 'label':
            labels[key].append((scan, row, sites[0].ink, sites[-1].ink))
            if 4 <= len(sites) <= 10:
                targets.append((scan, folio, row, sites, key))
        else:
            for i, j in spans(sites):
                text[key[i:j]].append((scan, row, sites[i].ink, sites[j-1].ink,
                                       key[i-1], key[j]))
    return targets, labels, text


def distinct(choices):
    # Hall's condition on the scan sets of the two or four pieces.
    return all(len(set().union(*subset)) >= n
               for n in range(1, len(choices)+1) for subset in combinations(choices, n))


def box_gap(a, b):
    x, y, u, v = a.box
    l, t, r, d = b.box
    return hypot(max(0, l-u, x-r), max(0, t-v, y-d))


def calculate():
    targets, labels, text = index()
    for scan, folio, row, sites, key in targets:
        def eligible(records):
            return {r[0] for r in records if abs(r[0]-scan) > 1}
        for cut in range(2, len(key)-1):
            a, b = sites[cut-1:cut+1]
            left, right = key[:cut], key[cut:]
            lab = [eligible(labels[left]), eligible(labels[right])]
            txt = [eligible(r for r in text[left] if r[5] != b.codes),
                   eligible(r for r in text[right] if r[4] != a.codes)]
            support = [distinct(group) for group in (lab, txt, lab + txt)]
            yield dict(scan=scan, folio=folio, row=row, sites=len(sites), cut=cut,
                       ink=a.ink, part=a.part, next=b.ink, g_left=a.codes[-1], g_right=b.codes[0],
                       raw=a.recorded or '-', earlier=a.previous or '-', trial=a.trial, grade=a.grade,
                       px=round(box_gap(a, b), 4), labels=int(support[0]), text=int(support[1]),
                       joint=int(support[2]), **dict(zip(('label_L','label_R','text_L','text_R'),
                       (','.join(map(str, sorted(s))) or '-' for s in lab+txt), strict=True)))


def stats(cuts):
    return dict(raw=sum(r['raw'] in ('clear','possible') for r in cuts),
                clear=sum(r['earlier']=='clear' for r in cuts),
                possible=sum(r['earlier']=='possible' for r in cuts),
                earlier=sum(r['earlier'] in ('clear','possible') for r in cuts),
                trial=sum(r['trial']=='space' for r in cuts),
                agree=sum((r['trial']=='space') == (r['earlier'] in ('clear','possible')) for r in cuts),
                open=sum(r['grade']=='open' for r in cuts),
                positive=sum(r['px']>0 for r in cuts),
                px20=sum(20 <= r['px'] <= 150 for r in cuts),
                px_sum=sum(r['px'] for r in cuts))


def report(cuts):
    for era, part in groupby(cuts, key=lambda r: 'early' if r['scan'] <= 134 else 'late'):
        rows_in_era = list(part)
        for test in ('labels','text','joint'):
            margin = {v: [r for r in rows_in_era if r[test]==v] for v in (1,0)}
            def counts(sample, mode):
                return dict(era=era, support=test, set=mode, n=len(sample),
                            labels_n=len({(r['scan'],r['row']) for r in sample}),
                            **stats(sample))
            yield counts(margin[1], 'supported')
            yield counts(margin[0], 'others')
            pool = defaultdict(list)
            for item in margin[0]:
                pool[item['g_left'],item['g_right']].append(item)
            pos, controls = [], []
            for item in margin[1]:
                same = pool[item['g_left'],item['g_right']]
                if same:
                    pos.append(item)
                    controls.append({k: v / len(same) for k,v in stats(same).items()})
            yield counts(pos, 'matched')
            yield dict(era=era, support=test, set='expected_from_matched', n=len(pos), labels_n='-',
                       **{k: round(sum(c[k] for c in controls), 4) for k in stats([])})


def save(path, data):
    with (HERE / path).open('w', newline='') as f:
        out = csv.DictWriter(f, fieldnames=data[0], delimiter='\t', lineterminator='\n')
        out.writeheader()
        out.writerows(data)


if __name__ == '__main__':
    data = list(calculate())
    assert len({(r['scan'], r['row'], r['cut']) for r in data}) == len(data)
    save('cuts.tsv', data)
    save('counts.tsv', list(report(data)))

"""Reconstruct the succession panels directly from edition 14. Run with python3."""
import csv
import hashlib
import json
from collections import Counter, defaultdict
from itertools import combinations, groupby
from math import isclose
from pathlib import Path
from statistics import mean

OUT = Path(__file__).resolve().parent
STUDY = OUT.parent
BOOK = STUDY.parents[1]
RESERVED = {37,38,39,40,73,74,75,76,101,102,103,104,119,120,131,132,
            145,146,147,148,167,168,175,176,191,192,199,200}
EXCLUDED = {128,129,130,132,156,164,165,171,179,181}
POCKET = {'same','different','triple','pair'}
SHA = 'd1cd1a2a4566e4d85c7984a03683cba72d660d5c673a70a4b73440833cce4193'


def source():
    raw = (BOOK / 'readings.js').read_bytes()
    if hashlib.sha256(raw).hexdigest() == SHA:
        return json.loads(raw.split(b'=', 1)[1].rstrip(b';\n'))['pages']
    # Use only the book's archival rollback if the current edition has advanced.
    import sys
    sys.path.insert(0, str(BOOK))
    from evidence.carry.previous import pages
    return pages('edition14')


def sign(x):
    return int(x > 0) - int(x < 0)


def bounds(boxes):
    return [fn(axis) for fn, axis in zip((min,min,max,max), zip(*boxes))]


def reconstruct():
    for page in source():
        scan = page['scan']
        if scan in EXCLUDED or not 3 <= scan <= 206:
            continue
        divisions = iter(page['divisions'])
        i = 0
        lines = {}
        for row, kind, runs in page['lines']:
            assigned = []
            valid = (kind == 'line' and row not in page.get('detachedRows', [])
                     and row not in page.get('layout', {}).get('open', []))
            for _, seg, *_, ms in runs:
                if next(divisions) == 'inside':
                    valid = False
                i += len(ms)
                for ink, parts in groupby(ms, key=lambda m: m[0]):
                    parts = list(parts)
                    ids = tuple(m[1] for m in parts if m[1] != '?' and not m[4])
                    key = '+'.join(m[2] or m[1] for m in parts)
                    assigned.append((seg, ink, ids if len(ids) == len(parts) else (), key,
                                     bounds(m[5] for m in parts)))
            if valid:
                assert row not in lines
                lines[row] = (assigned, page['evidence'][i-1][0] == 'stop')
        for row, (line, stop) in lines.items():
            inside = row+1 in lines and row-1 in lines and not (stop or lines[row-1][1])
            for _, section in groupby(line, key=lambda x:x[0]):
                section = list(section)
                _, inks, codes, tags, boxes = zip(*section)
                gaps = [999] + [b[0]-a[2] for a,b in zip(boxes,boxes[1:])]
                choices = [{('G64',):1,('G296',):-1}.get(c,0) for c in codes]
                for w in [10,15,20]:
                    # Split each section wherever the ink gap reaches the cut.
                    cuts = [i for i,d in enumerate(gaps) if d >= w]
                    complete = {}
                    for a,b in zip(cuts,cuts[1:]):
                        if max(gaps[a],gaps[b]) > 150 or b-a < 3 or not all(codes[a:b+1]):
                            continue
                        x = b-2
                        if not (codes[x-1] == ('G296',) and choices[x] and codes[b-1] == ('G75',)):
                            continue
                        # The published triple check also requires the site before
                        # that first cup to have an assignment.
                        if not codes[x-2]:
                            continue
                        stem = ' '.join(tags[a:x])
                        complete[b] = (stem,inks[a])
                        prior, first = complete.get(a, ('',''))
                        low = a
                        while low and gaps[low] <= 150 and codes[low-1]:
                            low -= 1
                        back = [choices[a-j] if a-j >= low else 0 for j in range(1,9)]
                        fixed = [choices[x-j] if x-j >= low else 0 for j in range(1,9)]
                        category = 'none'
                        if back[1]:
                            category = 'other'
                            if gaps[a-1] < w and codes[a-1] == ('G75',):
                                category = 'pair'
                                if a >= 3 and codes[a-3] == ('G296',) and gaps[a-2] < w:
                                    category = 'triple'
                        if prior:
                            category = 'same' if prior == stem else 'different'
                        yield dict(scan=scan, row=row, folio=page['label'], inner=int(inside),
                            width=w, sample='reserve' if scan in RESERVED else 'dev',
                            ink=inks[x], first=inks[a], last=inks[b-1], before=inks[a-1],
                            following=inks[b], box=' '.join(map(str,bounds(boxes[a:b]))),
                            stem=stem, length=b-a, prior=prior, priorfirst=first, kind=category,
                            startgap=gaps[a], endgap=gaps[b], outcome=choices[x],
                            dist=boxes[x][0]-boxes[a-2][0] if back[1] else '',
                            vote=sign(sum(back[1:4])) if low <= a-4 else 0,
                            **{f'back{j}':v for j,v in enumerate(back,1)},
                            **{f'fixed{j}':v for j,v in enumerate(fixed,1)},
                            unassigned=any(not s[2] for s in line), split=len(line)!=len(section))


def matched(raw, panel):
    total = Counter()
    same_row = Counter()
    for t in raw:
        k = t['scan'], t['stem'], t['outcome']
        total[k] += 1
        same_row[k,t['row']] += 1
    for t in raw:
        values = []
        for v in [-1,1]:
            k = t['scan'], t['stem'], v
            values.append(total[k] - same_row[k,t['row']])
        if sum(values):
            a,b = values
            yield dict(t,panel=panel,cups=a,loops=b,common=sign(b-a),expected=(b-a)/(a+b))


def check(filename, objects, keys):
    idx = {tuple(str(t[k]) for k in keys):t for t in objects}
    assert len(idx)==len(objects)
    with (STUDY / filename).open() as f:
        for record in csv.DictReader(f, delimiter='\t'):
            t = idx.pop(tuple(record[k] for k in keys))
            for key, value in record.items():
                if str(t[key]) != value:
                    assert isinstance(t[key],float) and isclose(t[key], float(value),abs_tol=1e-10), (key,t,value)
    assert not idx
    print(filename, len(objects), 'rows match')


def credit(t, m):
    return (1 + t['outcome'] * t[m])/2


def score(tests):
    for t in tests:
        names = ['any']
        if t['kind'] in POCKET:
            names.extend(['pocket', str(t['length']) if t['length']<7 else '7+',
                          'near' if t['dist'] < 160 else 'mid' if t['dist'] < 220 else 'far'])
            if t['kind'] != 'pair':
                names.append('aftercup')
            if t['prior']:
                names.extend(['both',t['kind']])
            else:
                names.append('incomplete')
        if t['kind']=='other':
            names.append('other')
        for sample in ['all',t['sample']]:
            for group in names:
                methods = ['back2']
                if group == 'any':
                    methods += [k for k in t if k.startswith(('back','fixed')) and k!='back2']
                if group in ('pocket','any','both','same','different','other','aftercup','incomplete'):
                    methods.append('vote')
                for m in methods:
                    if t[m]:
                        yield (t['width'],t['panel'],sample,group,m),t


def results(tests):
    bins = defaultdict(list)
    for k,t in score(tests):
        bins[k].append(t)
    for (width,inner,sample,group,method), cases in bins.items():
        delta = defaultdict(list)
        wins = 0
        for t in cases:
            wins += credit(t,method)
            delta[t['scan']].append((t['outcome'] - t['expected']) * t[method]/2)
        gains = [mean(v) for v in delta.values()]
        yield dict(width=width,inner=inner,sample=sample,group=group,method=method,
                   n=len(cases),scans=len(gains),wins=int(wins),chance=round(wins-sum(map(sum,delta.values())),3),
                   correct=round(wins/len(cases),5),scan_gain=round(mean(gains),5),
                   ahead=sum(x>1e-10 for x in gains),behind=sum(x< -1e-10 for x in gains),
                   **{k:mean(credit(t,k) for t in cases) for k in ('common','vote','fixed6')})


def save(path, records):
    with (OUT / path).open('w') as f:
        writer = csv.DictWriter(f, fieldnames=records[0], delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(records)


def sensitivity(raw):
    summary, contrasts = [], []
    for width in [15,10,20]:
        selected = [t for t in raw if t['inner'] and t['width']==width]
        for rule in ['study','clear','like']:
            population = [t for t in selected if rule!='clear' or not (t['split'] or t['unassigned'])]
            for name, group in [('pocket',POCKET),('different',{'different'}),('other',{'other'})]:
                pool = [t for t in population if t['kind'] in group or rule!='like']
                available = [t for t in matched(pool,1) if t['kind'] in group]
                for sample in ['dev','reserve']:
                    z = [t for t in available if t['sample']==sample]
                    if rule=='like':
                        for a,b in combinations(z,2):
                            if a['scan']!=b['scan'] or a['row']==b['row'] or a['stem']!=b['stem']:
                                continue
                            if a['back2']==b['back2'] or a['outcome']==b['outcome']:
                                continue
                            contrasts.append(dict(width=width,group=name,sample=sample,scan=a['scan'],
                                               first=a['ink'],second=b['ink'],agrees=int(a['outcome']==a['back2'])))
                    for s in ['total',*sorted({t['scan'] for t in z})]:
                        batch = [t for t in z if s=='total' or t['scan']==s]
                        ties = [t for t in batch if not t['common']]
                        against = [t for t in batch if t['common']==-t['back2']]
                        summary.append(dict(width=width,rule=rule,group=name,sample=sample,scan=s,
                            scans=len({t['scan'] for t in batch}), n=len(batch),
                            unassigned=sum(t['unassigned'] for t in batch),split=sum(t['split'] for t in batch),
                            either=sum(t['unassigned'] or t['split'] for t in batch),
                            repeat=sum(credit(t,'back2') for t in batch),
                            exchange=round(sum((1+t['back2']*t['expected'])/2 for t in batch),3),
                            loop=sum(t['outcome']==1 for t in batch),
                            common=sum(credit(t,'common') for t in batch),
                            tied=len(ties),repeat_tied=sum(credit(t,'back2') for t in ties),
                            conflict=len(against),repeat_conflict=sum(credit(t,'back2') for t in against)))
    save('controls.tsv',summary)
    save('contrasts.tsv',contrasts)


def main():
    raw=list(reconstruct())
    check('raw.tsv',raw,['width','scan','ink'])
    tests=[]
    for w in [10,15,20]:
        for panel in [0,1]:
            cases=[t for t in raw if t['width']==w and t['inner']>=panel]
            tests.extend(matched(cases,panel))
    check('tests.tsv',tests,['width','panel','scan','ink'])
    check('results.tsv',list(results(tests)),['width','inner','sample','group','method'])
    sensitivity(raw)


if __name__ == '__main__':
    main()

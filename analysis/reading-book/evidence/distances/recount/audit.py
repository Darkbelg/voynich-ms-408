"""Numerical cross-check of edition 9, starting from the book, then both raw reader files."""
import csv
import hashlib
import json
from collections import Counter
from itertools import groupby
from pathlib import Path
from statistics import median

OUT = Path(__file__).resolve().parent
D = OUT.parent
ROOT = D.parents[3]
BOOK = D.parents[1] / 'readings.js'
OVERLAP = {128, 129, 130, 132, 156, 164, 165, 171, 179, 181}
BATCHES = 'leaf root bud seed pod tree bark nut'.split()


def read(path):
    with (D / path).open() as fp:
        return list(csv.DictReader(fp, delimiter='\t'))


def write(name, rows):
    with (OUT / name).open('w') as fp:
        writer = csv.DictWriter(fp, delimiter='\t', fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def enumerate_book():
    """Group by physical site, cut fragments at every non-alternating boundary."""
    source = BOOK.read_bytes()
    print('Book SHA256', hashlib.sha256(source).hexdigest())
    pages = json.loads(source.split(b'=', 1)[1].rstrip(b';\n'))['pages']
    for page in pages:
        if page['scan'] in OVERLAP:
            continue
        d = iter(page['divisions'])
        for n, kind, runs in page['lines']:
            divisions = [next(d) for _ in runs]
            if kind != 'line' or n in page.get('detachedRows', []) or 'inside' in divisions:
                continue
            row = []
            for _, seg, *_, marks in runs:
                for ink, group in groupby(marks, key=lambda mark: mark[0]):
                    ms = list(group)
                    code = ms[0][1] if len(ms) == 1 and not ms[0][4] else None
                    box = [fn(m[5][i] for m in ms) for i, fn in enumerate([min,min,max,max])]
                    row.append(dict(ink=str(ink), seg=seg, code=code, box=box, part=str(ms[-1][3]),
                                    book='+'.join(m[2] or m[1] for m in ms)))
            assert len({s['ink'] for s in row}) == len(row)
            starts = [0] + [j for j, (a, b) in enumerate(zip(row, row[1:]), 1)
                            if a['seg'] != b['seg'] or {a['code'], b['code']} != {'G64','G75'}] + [len(row)]
            for lo, hi in zip(starts, starts[1:]):
                if hi-lo >= 4:
                    yield page, n, row, lo, hi
        assert next(d, None) is None


def readers():
    raw = {}
    seen = {t['ink'] for t in read('observations.tsv')}
    merged = read('series-observations.tsv')
    joined = {t['ink']: t for t in merged}
    assert len(joined) == len(merged)
    for batch in BATCHES:
        files = [read(f'{batch}/{fname}.tsv') for fname in ('locations', '1', '2')]
        for loc, a, b in zip(*files, strict=True):
            i = loc['ink']
            assert i == a['ink'] == b['ink'] and i not in raw
            data = joined[i]
            assert (data['batch'], data['box'], data['previous']) == (batch, loc['box'], str(int(i in seen)))
            for k, r, name in [(1,a,'first'),(2,b,'second')]:
                assert (data[name], data[f'gap{k}'], data[f'px{k}']) == (r['reading'], r['gap'], r['px'])
                assert r['observation']
            raw[i] = loc, a, b
    assert raw.keys() == joined.keys()
    return raw, joined


def diff(values, sites):
    def med(code):
        return median(v for v, s in zip(values, sites) if s['code'] == code)
    return med('G75') - med('G64')


def audit():
    runs = list(enumerate_book())
    raw, joined = readers()
    visited = set()
    chains, pairs, fours = [], [], []
    for (p,n,row,lo,hi), ref, alt in zip(runs, read('series-results.tsv'), read('alternation.tsv'), strict=True):
        sites = row[lo:hi]
        start, end = sites[0]['ink'], sites[-1]['ink']
        for site in row[max(0,lo-1):hi+1]:
            i = site['ink']
            visited.add(i)
            t = joined[i]
            assert (p['source'], ' '.join(map(str,site['box']))) == (raw[i][0]['file'],t['box'])
            assert (str(p['scan']),p['label'],str(n),site['part'],site['book']) == tuple(t[f] for f in ('scan','folio','row','part','book'))
        box = [b['box'][0] - a['box'][2] for a,b in zip(sites, sites[1:])]
        assert alt['internal'] == ' '.join(map(str,box))
        for t in (ref,alt):
            assert (str(p['scan']), start, end, str(len(sites))) == tuple(t[f] for f in ('scan','first','last','length'))
        assert diff(box,sites) == float(ref['direction_box']) == float(alt['direction'])
        context = dict(scan=p['scan'], folio=p['label'], row=n, first=start, last=end, length=hi-lo,
                       start_group=sites[0]['code'], sample=alt['sample'], batch=joined[start]['batch'])
        local = dict(photo=str(ROOT / p['source']), yale=p['yale'],
                     reader1=str(D / context['batch'] / '1.tsv'), reader2=str(D / context['batch'] / '2.tsv'))
        assert Path(local['reader1']).is_file() and Path(local['reader2']).is_file()
        assert local['photo'] == alt['local'] and Path(local['photo']).is_file()
        details = {}
        for k in (1,2):
            def obs(s):
                return raw[s['ink']][k]
            px = [int(obs(s)['px']) for s in sites[:-1]]
            gaps = [obs(s)['gap'] for s in sites[:-1]]
            tags = [obs(s)['reading'] for s in sites]
            firm = all(t == s['book'] for t,s in zip(tags,sites))
            allow = all(t.strip('[]') == s['book'] for t,s in zip(tags,sites))
            delta = diff(px, sites)
            before = obs(row[lo-1])['gap'] if lo else 'edge'
            after = obs(sites[-1])['gap']
            for field, val in [('before',before),('after',after),('firm',int(firm)),('allow',int(allow)),
                               ('px',' '.join(map(str,px)))]:
                assert ref[f'{field}{k}'] == str(val), (start, k, field)
            assert float(ref[f'direction{k}']) == delta
            details[f'gaps{k}'] = ' '.join(gaps)
            details[f'px{k}'] = ref[f'px{k}']
            details[f'delta{k}'] = delta
            details[f'before{k}'] = before
            details[f'after{k}'] = after

        def status(i):
            if i < 0 or i+1 >= len(row) or row[i]['seg'] != row[i+1]['seg']:
                return 'edge'
            a,b = raw[row[i]['ink']][1:]
            if any(r['px'].isdigit() and int(r['px']) > 150 for r in (a,b)):
                return 'drawing'
            if a['gap'] == b['gap'] and a['gap'] in ('clear','close') and all(r['px'].isdigit() for r in (a,b)):
                return a['gap']
            return 'open'

        def exact(s):
            return all(r['reading'] == s['book'] for r in raw[s['ink']][1:])

        gaps = [status(i) for i in range(lo,hi-1)]
        T = [s['code']=='G75' for s in sites[:-1]]
        px = [[int(raw[s['ink']][k]['px']) for s in sites[:-1]] for k in (1,2)]
        absolute = all(g == ('clear' if high else 'close') for g, high in zip(gaps,T))
        ordered = all(min(x for x,h in zip(v,T) if h) > max(x for x,h in zip(v,T) if not h) for v in px)
        bands = all((20<=x<=150 if h else 0<=x<=6) for v in px for x,h in zip(v,T))
        firm = all(map(exact,sites))
        clean = all(g in ('close','clear') for g in gaps)
        previous = any(joined[s['ink']]['previous']=='1' for s in sites)
        chains.append(dict(**context,firm=int(firm), measured=int('drawing' not in gaps),clean=int(clean),
                           positive=int(min(details['delta1'],details['delta2'])>0),ordered=int(ordered),
                           absolute=int(absolute),bands=int(bands),**details,previous=int(previous),
                           left=status(lo-1),right=status(hi-1),**local))
        for i in range(lo,hi-3):
            states = [status(j) for j in range(i-1, i+4)]
            fours.append(dict(**context,ink=row[i]['ink'],end_ink=row[i+3]['ink'],lead=row[i]['code'],
                              firm=int(all(map(exact,row[i:i+4]))),left=states[0],middle=' '.join(states[1:4]),
                              right=states[4],two_clear=int(states[0]==states[4]=='clear'),**local))
        for i in range(lo, hi-1):
            left, middle, right = map(status, [i-1,i,i+1])
            inside = lo < i and i+2 < hi
            isolated = left == right == 'clear' and middle == 'close'
            pairs.append(dict(**context,ink=row[i]['ink'],end_ink=row[i+1]['ink'],lead=row[i]['code'],
                              internal=int(inside),left=left,middle=middle,right=right,
                              firm_pair=int(all(map(exact,row[i:i+2]))),firm_chain=int(firm),clean_chain=int(clean),
                              two_clear=int(left==right=='clear'),isolated=int(isolated),**local))
    assert raw.keys() == visited
    print(len(visited),'raw observations per reader,',len(runs),'runs,',len({r['scan'] for r in chains}),'scans')
    write('chains.tsv',chains)
    write('pairs.tsv',pairs)
    write('fours.tsv',fours)
    return chains,pairs,fours


def summarize(chains,pairs,fours):
    print('Chains   n  both positive  strictly ordered  categorical rhythm  box bands on low strokes')
    for name,q in [('all',chains),('no drawings',[r for r in chains if r['measured']]),
                  ('firm',[r for r in chains if r['firm'] and r['measured']]),
                  ('clear calls',[r for r in chains if r['clean']]),
                  ('firm and clear calls',[r for r in chains if r['clean'] and r['firm']]),
                  ('firm and clear, previously absent',[r for r in chains if r['clean'] and r['firm'] and not r['previous']]),
                  ('firm and clear, 5+',[r for r in chains if r['clean'] and r['firm'] and r['length']>4])]:
        print(name,len(q),*[sum(r[k] for r in q) for k in ('positive','ordered','absolute','bands')])
    print('Pairs  n  two clear sides  two clear sides and close inside  distinct runs isolated  distinct scans isolated')
    for lead in ('G64','G75'):
        s = [r for r in pairs if r['lead']==lead]
        for name,q in [('all',s), ('firm pair',[r for r in s if r['firm_pair']]),
                       ('measurable',[r for r in s if not {'drawing','edge'} & {r['left'],r['middle'],r['right']}]),
                       ('distinct calls',[r for r in s if {r['left'],r['middle'],r['right']} <= {'clear','close'}]),
                       ('firm and clear chain',[r for r in s if r['firm_chain'] and r['clean_chain']]),
                       ('internal only',[r for r in s if r['internal']]),
                       ('internal firm and clear',[r for r in s if r['internal'] and r['firm_chain'] and r['clean_chain']])]:
            print(lead,name,len(q),sum(r['two_clear'] for r in q),sum(r['isolated'] for r in q),
                  *[len({r[k] for r in q if r['isolated']}) for k in ['first','scan']])
        print('Three interval states',Counter((r['left'],r['middle'],r['right']) for r in s))
        print('Isolated pairs start at',*(r['ink'] for r in s if r['isolated']))
    print('Maximal chains with clear outer flanks',sum(r['left']==r['right']=='clear' for r in chains))
    print('Four-site windows',len(fours), 'with both flanks clear', [(r['ink'],r['middle']) for r in fours if r['two_clear']])
    print('Firm unambiguous categorical failures start at',*(r['first'] for r in chains if r['clean'] and r['firm'] and not r['absolute']))


if __name__ == '__main__':
    summarize(*audit())

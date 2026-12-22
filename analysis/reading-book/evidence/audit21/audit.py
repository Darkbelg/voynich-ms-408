"""Recount the geometrical matches in edition 20 using only reading-book fields and star coordinates."""
import csv
import hashlib
import json
from collections import defaultdict
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
BOOK = HERE.parents[1] / 'readings.js'
STARS = HERE.parents[2] / 'blocks/tests/stars.tsv'
RULES = ('body', 'centre', 'top', 'mid', 'shift', 'prev_top', 'next_top', 'prev_mid', 'next_mid')
SUBSETS = {'reserve': {191,192,199,200}, 'seen': {183,187,188}}


def save(name, rows):
    with (HERE/name).open('w', newline='') as dest:
        out = csv.DictWriter(dest, rows[0], delimiter='\t', lineterminator='\n')
        out.writeheader()
        out.writerows(rows)


def positions(page):
    # Union all parts at an ink number, including expanded G13. Aliases aren't extra sites.
    result = []
    offset = 0
    excluded = set(page.get('layout', {}).get('open', [])) | set(page.get('detachedRows', []))
    for n, kind, runs in page['lines']:
        flags = page['divisions'][offset:offset+len(runs)]
        offset += len(runs)
        if kind != 'line':
            continue
        boxes = defaultdict(list)
        for run in runs:
            for mark in run[5]:
                boxes[mark[0]].append(mark[5])
        merged = [(min(l), min(t), max(r), max(b)) for l,t,r,b in (zip(*v) for v in boxes.values())]
        x, top, _, bottom = merged[0]
        body = median((a+b)/2 for _,a,_,b in (merged[1:6] or merged[:1]))
        result.append(dict(n=n, x=x, right=max(r[2] for r in merged), top=top, centre=(top+bottom)/2,
                           body=body, good=n not in excluded and 'inside' not in flags))
    assert offset == len(page['divisions'])
    return result


def page_matches(page, stars):
    lines = positions(page)
    left = median(r['x'] for r in lines)
    edge = sorted(r['right'] for r in lines)[(9*len(lines)-1)//10]
    pitch = median(b['body']-a['body'] for a,b in zip(lines, lines[1:]))
    blanks = {}
    coords = []
    for i, line in enumerate(lines):
        prev, nxt = lines[i-1], lines[(i+1) % len(lines)]
        n, y = line['n'], line['body']
        if i and prev['good'] and line['good'] and n == prev['n']+1:
            blanks[n] = (edge-prev['right'])/(edge-left)
        pt, nt = y+prev['top']-prev['body'], y+nxt['top']-nxt['body']
        heights = (y,line['centre'],line['top'],(y+line['top'])/2,y-pitch/2,pt,nt,(y+pt)/2,(y+nt)/2)
        coords.append((n,line['x'],dict(zip(RULES,heights,strict=True))))
    out = []
    for order, x, y in stars:
        eligible = [(n,h) for n,u,h in coords if x-50 <= u <= left+300]
        row = dict(scan=page['scan'], order=order, x=x, y=y)
        for rule in RULES:
            (d,n),(d2,n2) = sorted((abs(h[rule]-y),n) for n,h in eligible)[:2]
            row[rule] = n
            row[rule+'_px'] = d
            row[rule+'_margin'] = d2-d
        out.append(row)
    return lines[0]['n'], blanks, out


def evaluate(results, scans, name, pct, rule):
    first = set()
    turns = set()
    short = set()
    predictions = set()
    distances = []
    ties = 0
    for s in scans:
        start, blanks, rows = results[s]
        first.add((s,start))
        turns.update((s,n) for n in blanks)
        short.update((s,n) for n,f in blanks.items() if f >= pct/100)
        predictions.update((s,row[rule]) for row in rows)
        distances.extend(row[rule+'_px'] for row in rows)
        ties += sum(row[rule+'_margin']==0 for row in rows)
    hit = predictions & short
    extra = (predictions & turns) - short
    return dict(subset=name, pct=pct, rule=rule, stars=len(distances), unique=len(predictions),
                duplicates=len(distances)-len(predictions), first=len(predictions & first),
                excluded=len(predictions-turns-first), turns=len(turns), short=len(short),
                hit=len(hit), extra=len(extra), missed=len(short-hit), median_px=median(distances),
                max_px=max(distances), ties=ties)


def edition20():
    raw = BOOK.read_bytes()
    if hashlib.sha256(raw).hexdigest() == '2cad92b4ed069fd506283146817f22637a1ed5b2b44203f748e47a48ce379f3b':
        return json.loads(raw.decode().removeprefix('const manuscript=').rstrip(';\n'))['pages']
    from ..carry.previous import pages
    return pages('edition20')


def main_table(name):
    with (HERE.parent/'turn21'/name).open() as f:
        yield from csv.DictReader(f, delimiter='\t')


def compare(results, subsets):
    # Compare only after completing all independent calculations.
    names = dict(zip(RULES, 'body first head middle half before after midBefore midAfter'.split(), strict=True))
    ref = {(int(r['scan']),int(r['order'])):r for r in main_table('stars.tsv')}
    assert len(ref) == 299
    line_ref = {(int(r['scan']),int(r['row'])):r for r in main_table('lines.tsv')}
    for scan, (_, blanks, rows) in results.items():
        valid = {n:float(row['blank']) for (s,n),row in line_ref.items() if s==scan and row['valid']=='1'}
        assert valid == blanks, scan
        for row in rows:
            key = scan, row['order']
            other = ref.pop(key)
            assert all(row[field] == float(other[field]) for field in ('x','y'))
            for rule, method in names.items():
                for suffix, extra in [('', ''), ('_px','Dist'), ('_margin','Lead')]:
                    assert row[rule+suffix] == float(other[method+extra]), (key,rule,suffix)
                assert str(row['order']) in line_ref[scan,row[rule]][method].split()
    assert not ref
    stats = {(t['sample'], int(100*float(t['blank'])), t['method']):t for t in main_table('scores.tsv')}
    assert len(stats) == 675
    for name, scans in {**subsets, **{str(s):{s} for s in results}}.items():
        for pct in [10,15,20]:
            for rule, method in names.items():
                key = ('leads' if name == 'seen' else name, pct, method)
                t = stats.pop(key)
                z = evaluate(results, scans, name, pct, rule)
                assert all(z[field] == int(t[field]) for field in ('duplicates','first','excluded','extra','missed')), key
                assert z['stars'] == int(t['placed']) and z['hit'] == int(t['matched']), key
                assert z['turns']-z['short']-z['extra'] == int(t['ordinary']), key
    assert not stats
    print('Matched all 2,691 assignments, distances and margins, 935 eligible turns and all 675 score rows.')


def main():
    assert hashlib.sha256(STARS.read_bytes()).hexdigest() == 'b14d35d8a4b77d42e37142dffa0119b3293620b9a3fbd26a6c5cab84139c72cc'
    grouped = defaultdict(list)
    with STARS.open() as f:
        for record in csv.DictReader(f, delimiter='\t'):
            grouped[int(record['scan'])].append((int(record['order']),float(record['x']),float(record['y'])))
    assert len(grouped) == 21 and sum(map(len,grouped.values())) == 299
    pages = edition20()
    results = {p['scan']:page_matches(p,grouped[p['scan']]) for p in pages if p['scan'] in grouped}
    scans = set(results)
    subsets = {'all':scans, **SUBSETS, 'other':scans-set.union(*SUBSETS.values())}
    save('matches.tsv',[row for _,_,rows in results.values() for row in rows])
    summary = [evaluate(results, sub, name, pct, rule)
               for name,sub in subsets.items() for pct in [15,10,20] for rule in RULES]
    save('summary.tsv', summary)
    compare(results,subsets)
    for scan in sorted(scans):
        print(scan, *(evaluate(results,{scan},scan,15,r)['hit'] for r in RULES))


if __name__ == '__main__':
    main()

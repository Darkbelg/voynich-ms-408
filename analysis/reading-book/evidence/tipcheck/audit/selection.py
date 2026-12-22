"""Reconstruct the two continuation samples from the published book and inventory."""
import csv
import json
from itertools import groupby
from collections import Counter, defaultdict
from verify import packet, read, BASE

ANALYSIS = BASE.parents[2]


def screen():
    with (ANALYSIS/'dictionary/10-review/visual/symbols/current/locations.tsv').open() as f:
        composite = {(int(r['scan']),int(r['ink'])) for r in csv.DictReader(f,delimiter='\t')
                     if r['code']=='G13'}
    pages = json.loads((ANALYSIS/'reading-book/readings.js').read_text().split('=',1)[1].rstrip(';\n'))['pages']
    for page in pages:
        s = page['scan']
        if s in {128,132,156,164,165,171,179,181}:
            continue
        divisions = iter(page['divisions'])
        for row,kind,runs in page['lines']:
            boundaries = [next(divisions) for _ in runs]
            if kind != 'line' or 'inside' in boundaries:
                continue
            sites = []
            for run in runs:
                for ink,members in groupby(run[-1], key=lambda m:m[0]):
                    parts = list(members)
                    code = tuple(int(p[1][1:]) for p in parts) if all(
                        not p[4] and p[1]!='?' for p in parts) else ()
                    box = tuple(f(p[5][i] for p in parts) for i,f in enumerate((min,min,max,max)))
                    sites.append((run[1],str(ink),code,box))
            for i in range(3,len(sites)):
                frame = sites[i-3:i+1]
                if [x[2] for x in frame[:3]] != [(1,), (87,), (3,)] or len({x[0] for x in frame})!=1:
                    continue
                seg,end,code,box = frame[-1]
                if code == (75,):
                    ending = 'G75'
                elif code and (s,int(end)) in composite:
                    ending = 'G13'
                else:
                    continue
                follow = []
                for item in sites[i+1:i+3]:
                    if item[0] != seg:
                        break
                    follow.append(item)
                site = dict(scan=str(s),row=str(row),ink=frame[2][1],end_id=end,ending=ending)
                yield site,box,follow


def audit():
    sample = packet()
    initial = {r['scan'] for r in sample}
    continuous = {r['scan'] for r in read(ANALYSIS/'grounding/left-loop/merged.tsv')
                  if r['sample'] in ('first','second')}
    assert len(continuous) == 15
    frame = list(screen())
    assert Counter((d['scan'],d['ink'],d['end_id'],d['ending']) for d,_,_ in frame) == Counter(
        (r['scan'],r['ink'],r['following'],r['outcome']) for r in read(BASE.parent/'tips/sites.tsv')
        if r['left']=='G1' and r['outcome'] in ('G13','G75'))
    grouped = defaultdict(list)
    for r,_,_ in frame:
        if r['scan'] not in continuous | {'135','145'}:
            grouped[r['scan'],r['ending']].append(r['ink'])
    selected = {s for s,e in grouped if min(len(grouped.get((s,g),[])) for g in ('G13','G75')) >= 3}
    assert selected == initial
    assert {ink for (s,e),inks in grouped.items() if s in selected for ink in inks[:3]} == {r['ink'] for r in sample}
    answers = {r['ink']:r for r in sample}
    first,other = [],[]
    screened = 0
    for site,box,follow in frame:
        s = site['scan']
        if s in {'135','145'}:
            continue
        if s in initial and site['ink'] not in answers:
            continue
        _,oid,codes,nextbox = follow[0] if follow else (None,'',(),None)
        site.update(next_id=oid,next_codes=str(codes) if codes else '',box=str(nextbox) if nextbox else '')
        if s in initial:
            a = answers[site['ink']]
            tip = a['reading1'] if a['reading1']==a['reading2'] and a['reading1'] in ('G3a','G3b') else ''
            wide = all(g.isdigit() and int(g)>=20 for g in (a['gap1'],a['gap2']))
            first.append(dict(site,tip=tip,wide=str(int(wide))))
        else:
            screened += 1
            if not codes:
                continue
            gap = nextbox[0]-box[2]
            j = int(codes==(1,))
            rest = follow[j] if j<len(follow) and follow[j][2] else None
            other.append(dict(site,continuous=str(int(s in continuous)),gap=str(gap),
                              wide=str(int(20<=gap<=150)),remainder=str(rest[2]) if rest else '',
                              rest_id=rest[1] if rest else ''))
    for rows,name in [(first,'following'),(other,'other-sites')]:
        contents = read(BASE/(name+'.tsv'))
        assert len(rows)==len(contents)
        for actual,recorded in zip(rows,contents):
            assert actual == recorded, (actual,recorded)
        print(name,len(rows),'rows,',len({r['scan'] for r in rows}),'scans,',
              sum(bool(r['next_codes']) for r in rows),'firm next sites')
    print(len(frame),'frame candidates,',screened,'transfer candidates before successor filter')


if __name__ == '__main__':
    audit()

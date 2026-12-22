"""Recount openings directly from the live offline reading book. Run with Python 3.10+."""
import csv
import json
from collections import defaultdict
from dataclasses import dataclass
from itertools import groupby
from pathlib import Path
from statistics import quantiles, median

HERE = Path(__file__).resolve().parent
BOOK = HERE.parents[2] / "readings.js"
# Scan lists transcribed from evidence/model.py so no study scripts are imported.
RESERVE = {n for a,b in [(37,40),(73,76),(101,104),(119,120),(131,132),(145,148),
                       (167,168),(175,176),(191,192),(199,200)] for n in range(a,b+1)}
PARTS = {128,132,156,164,165,171,179,181}
LEFT = {"G75","G9","G54","G63"}
ENDS = {"layout","star","reviewed","lower","upper"}


@dataclass
class Spot:
    ink: int
    segment: int
    codes: tuple
    box: tuple
    lastpart: int

    @property
    def final(self):
        return self.codes[-1] if self.codes else None

    def coords(self):
        return ' '.join(map(str,self.box))


def rows(page):
    # The book binds divisions to runs, whereas a single location may have several parts.
    offset = 0
    seen = set()
    for number,kind,runs in page['lines']:
        flags = page['divisions'][offset:offset+len(runs)]
        offset += len(runs)
        if kind != 'line' or 'inside' in flags:
            yield None
            continue
        spots = []
        for seg,marks in ((run[1],run[-1]) for run in runs):
            for ink,group in groupby(marks, key=lambda mark: mark[0]):
                assert ink not in seen
                seen.add(ink)
                marks = list(group)
                codes = tuple(m[1] for m in marks) if all(m[1]!='?' and not m[4] for m in marks) else ()
                x,y,r,b = zip(*(m[5] for m in marks))
                spots.append(Spot(ink,seg,codes,(min(x),min(y),max(r),max(b)),marks[-1][3]))
        state = ('unknown' if number in page['layout']['open'] else
                 'end' if flags[-1] in ENDS else 'wrap')
        yield number, state, spots
    assert offset == len(page['divisions'])


def events(page):
    scan = page['scan']
    previous = None
    for row in rows(page):
        if row is not None:
            number,state,spots = row
            adjacent = previous and previous[0]+1 == number
            edge = previous[1] if adjacent else 'unknown'
            rank = ('first' if number == 1 or edge=='end' else
                    'later' if edge=='wrap' else 'unknown')
            for pos,ring in enumerate(spots):
                if ring.codes != ('G87',):
                    continue
                extra = spots[pos-1] if pos and spots[pos-1].codes == ('G1',) else None
                if extra and extra.segment != ring.segment:
                    continue
                start = pos - int(extra is not None)
                if start:
                    left = spots[start-1]
                    location = 'same' if left.segment == ring.segment else 'fragment'
                elif edge != 'unknown':
                    left = previous[2][-1]
                    location = edge
                else:
                    continue
                if left.final not in LEFT:
                    continue
                nxt = spots[pos+1] if pos+1<len(spots) else None
                valid = bool(nxt and nxt.segment == ring.segment and nxt.codes)
                gap = ring_gap = span = tail = ''
                if location in ('same','fragment'):
                    gap = (extra or ring).box[0] - left.box[2]
                    ring_gap = ring.box[0] - left.box[2]
                    if extra:
                        span = extra.box[2]-extra.box[0]
                        tail = ring.box[0]-extra.box[2]
                        assert gap+span+tail == ring_gap
                yield dict(scan=scan,folio=page['label'],sample='reserve' if scan in RESERVE else 'development',
                           row=number,rank=rank,location=location,
                           left_ink=left.ink,left_part=left.lastpart,left_group=left.final,left_box=left.coords(),
                           has_G1=int(bool(extra)),G1_ink=extra.ink if extra else '',G1_box=extra.coords() if extra else '',
                           ring_ink=ring.ink,ring_box=ring.coords(),follower_ink=nxt.ink if valid else '',
                           firm_next=int(valid),G3_next=int(valid and nxt.codes==('G3',)),
                           gap=gap,ring_gap=ring_gap,G1_width=span,G1_to_ring=tail)
        previous = row


def width(x):
    if x < -25: return '<-25'
    if x < 20: return '-25..19'
    if x < 40: return '20..39'
    if x < 60: return '40..59'
    if x <= 150: return '60..150'
    return '>150'


def strata(data):
    for name in ['same','fragment','wrap','end']:
        subset = [r for r in data if r['location']==name]
        yield name,subset
        if name != 'same':
            continue
        for field in ('rank','gap','ring_gap'):
            by = defaultdict(list)
            for r in subset:
                by[r[field] if field=='rank' else width(r[field])].append(r)
            for level in sorted(by):
                yield field+' '+level,by[level]


def compare(data):
    # Within each scan a pair contributes weight 1/(n75+nOther).
    by = defaultdict(lambda: [[],[]])
    for r in data:
        by[r['scan']][int(r['left_group']!='G75')].append(r['has_G1'])
    result = {}
    for i,base in enumerate(('G75','others')):
        all_obs = [v for vals in by.values() for v in vals[i]]
        result[base+'_G1'] = sum(all_obs)
        result[base+'_n'] = len(all_obs)
        result[base+'_pct'] = round(100*sum(all_obs)/len(all_obs),2) if all_obs else ''
    weights,delta = [],[]
    positive = negative = 0
    for a,b in by.values():
        na,nb = len(a),len(b)
        if na and nb:
            weights.append(na*nb/(na+nb))
            d = (sum(a)*nb-sum(b)*na)/(na+nb)
            delta.append(d)
            positive += d>0
            negative += d<0
    return dict(**result,paired_scans=len(weights),positive=positive,negative=negative,
                weight=round(sum(weights),3),difference_pp=round(100*sum(delta)/sum(weights),2) if weights else '')


def rates(observations):
    for test in ('G3_next','firm_next','any'):
        for split in ('all','development','reserve'):
            data = [r for r in observations if (test=='any' or r[test]) and (split=='all' or split==r['sample'])]
            for name,subset in strata(data):
                yield dict(test=test,sample=split,subset=name,**compare(subset))


def paired(observations):
    """Repeat the two comparisons on identical scans with identical weights."""
    for test in ('G3_next','firm_next'):
        by = defaultdict(lambda: {loc:[[],[]] for loc in ('same','wrap')})
        for r in observations:
            loc = r['location']
            if r[test] and loc in ('same','wrap'):
                by[r['scan']][loc][int(r['left_group']!='G75')].append(r['has_G1'])
        for scan,pairs in sorted(by.items()):
            if all(a and b for a,b in pairs.values()):
                a,b = pairs['wrap']
                values = dict(test=test,scan=scan,weight=len(a)*len(b)/(len(a)+len(b)))
                for loc,(a,b) in pairs.items():
                    values.update({loc+'_G75_G1':sum(a),loc+'_G75_n':len(a),
                                   loc+'_others_G1':sum(b),loc+'_others_n':len(b),
                                   loc+'_pp':100*(sum(a)/len(a)-sum(b)/len(b))})
                yield values


def geometry(observations):
    for loc in ('same','fragment'):
        for base in ('G75','others','all'):
            for extra in (0,1):
                subset = [r for r in observations if r['G3_next'] and r['location']==loc and r['has_G1']==extra
                          and (base=='all' or (base=='G75')==(r['left_group']=='G75'))]
                for field in ('gap','ring_gap','G1_width','G1_to_ring'):
                    xs = [r[field] for r in subset if r[field]!='']
                    if not xs: continue
                    q = quantiles(xs, n=4, method='inclusive') if len(xs)>1 else xs*3
                    yield dict(location=loc,left=base,has_G1=extra,field=field,n=len(xs),
                               minimum=min(xs),q1=q[0],median=median(xs),q3=q[2],maximum=max(xs))


def save(file,rows):
    with (HERE/file).open('w') as f:
        writer = csv.DictWriter(f, fieldnames=rows[0], delimiter='\t',lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


if __name__ == '__main__':
    book = json.loads(BOOK.read_text().strip().removeprefix('const manuscript=').removesuffix(';'))
    observations = [r for page in book['pages'] if page['scan'] not in PARTS for r in events(page)]
    save('events.tsv',observations)
    save('rates.tsv',list(rates(observations)))
    save('widths.tsv',list(geometry(observations)))

    common = list(paired(observations))
    save('paired.tsv',common)
    for test,group in groupby(common, key=lambda x:x['test']):
        pairs = list(group)
        weight = sum(r['weight'] for r in pairs)
        print(test,len(pairs),'common scans, matched differences in percentage points')
        for loc in ('same','wrap'):
            print(loc, round(sum(r[loc+'_pp']*r['weight'] for r in pairs)/weight,2))

"""Recount expanded sequences and control for the two central sites. Python 3.10+."""
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean, median
from math import comb
from itertools import groupby
import csv
import json
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
CURRENT = ROOT / 'analysis/dictionary/10-review/visual/symbols/current'
BOOK = ROOT / 'analysis/reading-book/readings.js'
TARGET = ['G64','G57','G8','G8','G9']
PAIR = ['G13.2','G64']


def read(file):
    with (CURRENT/file).open() as f:
        yield from csv.DictReader(f, delimiter='\t')


def save(file, rows):
    with (HERE/file).open('w') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def positions():
    """Verify expanded order within runs independently of the book export."""
    expected = defaultdict(list)
    with subprocess.Popen(['node', ROOT/'analysis/parallel/inventory.cjs', '--mode', 'parts'],
                          stdout=subprocess.PIPE) as proc:
        for record in proc.stdout:
            m = json.loads(record)
            if m['status'] in ['form','open'] and not m['feature']:
                expected[m['word']].append([m['id'],m['code'] or '?',m['variant'] or '',m['part'] or 0,
                                            int(m['tentative']),m['box']] + ([m['aliases']] if m['aliases'] else []))
        assert not proc.wait()
    return expected


def gather():
    expected = positions()
    locs = {}
    total = Counter()
    opened = {int(row['ink']) for row in read('held.tsv')}
    runs = {int(row['word']):row for row in read('words.tsv')}
    for row in read('locations.tsv'):
        identity = int(row['ink']), int(row['part'] or 0)
        if row['status']=='form':
            total[row['code']] += 1
        if row['code']=='G13':
            row['code'] += '.'+row['slants']
        row['coords'] = list(map(int,row['box'].split()))
        key = (int(row['scan']), *identity)
        assert key not in locs
        locs[key] = row
    for row in read('key.tsv'):
        if row['code'] in TARGET+['G13']:
            assert total[row['code']]==int(row['occurrences'])
    pages = json.loads(BOOK.read_text().strip().removeprefix('const manuscript=').removesuffix(';'))['pages']
    singles, doubles, windows, nearby = [], [], [], []
    for p in pages:
        scan = p['scan']
        for n,kind,words in p['lines']:
            raw = []
            for w,s,_,_,_,marks in words:
                assert marks == expected.pop(w)
                assert int(runs[w]['segment'])==s
                raw.extend(marks)
            sites = []
            codes = []
            for mark in raw:
                ink,code,var,part,tent,box,*_ = mark
                codes.append(code)
                base = locs.get((scan,ink,0))
                whole = base is not None and base['code'].startswith('G13.')
                if whole and part>1:
                    sites[-1]['last'] = box
                    continue
                row = base if whole else locs[scan,ink,part]
                if not whole:
                    assert (row['code'] or '?') == code
                if code=='?':
                    assert ink in opened
                sites.append(dict(row,first=box,last=box))
            info = dict(scan=scan,folio=sites[0]['folio'],row=n,kind=kind)
            for i,code in enumerate(codes):
                if code!='G64' or codes[i:i+5]!=TARGET:
                    continue
                repeat = codes[i:i+10]==TARGET*2
                for out,size in [(singles,5)]+([(doubles,10)] if repeat else []):
                    block = raw[i:i+size]
                    tails = [len(set(m[0] for m in block[j+1:j+5])) for j in range(0,size,5)]
                    gaps = [b[5][0]-a[5][2] for a,b in zip(block,block[1:])] if kind=='line' else []
                    out.append(dict(info, start=block[0][0], tail_ink_counts=join(tails),
                                    ids=join(m[0] for m in block), parts=join(m[3] for m in block),
                                    tentative=int(any(m[4] for m in block)), variants=join(m[2] or '-' for m in block),
                                    boxes=' | '.join(join(m[5]) for m in block), gaps=join(gaps),
                                    margin=gaps[4]-max(gaps[:4]+gaps[5:]) if size==10 and gaps else ''))
            # Additional descriptive comparison with successive, separated copies.
            starts = [i for i in range(len(sites)-1) if sites[i]['code']=='G64' and sites[i+1]['code']=='G13.2']
            for i,j in zip(starts,starts[1:]):
                block = sites[i:j+2]
                if (kind!='line' or len(set(m['segment'] for m in block))>1 or
                    len(set(m['panels'] for m in block))>1 or any(
                        m['status']!='form' or m['tentative']!='0' for m in block)):
                    continue
                nearby.append(dict(info,panel=block[0]['panels'],segment=block[0]['segment'],
                                    ink=field(block,'ink'),intervening=j-i-2,
                                    L=block[1]['coords'][0]-block[0]['coords'][2],
                                    R=block[-1]['coords'][0]-block[-2]['coords'][2],
                                    boxes=' | '.join(m['box'] for m in block)))
            for i in range(len(sites)-3):
                a = sites[i:i+4]
                if [m['code'] for m in a[1:3]] != PAIR:
                    continue
                left, right = a[0]['code']=='G64', a[3]['code']=='G13.2'
                mode = {(True,True):'repeat',(False,True):'left_changed',
                        (True,False):'right_changed',(False,False):'both_changed'}[left,right]
                continuous = kind=='line' and len(set(m['segment'] for m in a))==1 and len(set(m['panels'] for m in a))==1
                eligible = continuous and all(m['status']=='form' and m['tentative']=='0' for m in a)
                r = dict(info, panel=a[1]['panels'],segments=field(a,'segment'),sites=field(a,'code'),
                         category=mode,ink=field(a,'ink'),parts=field(a,'part'),aliases=field(a,'aliases'),
                         variants=field(a,'variant'),tips=field(a,'return_variant'),contacts=field(a,'contact'),
                         tentative=field(a,'tentative'),words=field(a,'word'),
                         eligible=int(eligible),boxes=' | '.join(m['box'] for m in a),
                         ends=' | '.join(str(m['first'][0])+' '+str(m['last'][2]) for m in a),
                         file=str(ROOT/p['source']),yale=p['yale'])
                if kind=='line':
                    for tag,x,y in [('', 'coords', 'coords'), ('parts_', 'last', 'first')]:
                        l,c,h = [v[y][0]-u[x][2] for u,v in zip(a,a[1:])]
                        r.update({tag+'L':l,tag+'C':c,tag+'R':h,tag+'margin':c-max(l,h)})
                    mid = [sum(m['coords'][::2])/2 for m in a]
                    l,c,h = [v-u for u,v in zip(mid,mid[1:])]
                    r.update(mid_L=l,mid_C=c,mid_R=h,mid_margin=c-max(l,h))
                windows.append(r)
    assert not expected
    assert [(r['scan'],r['start']) for r in doubles] == [
        (r['scan'],int(r['ink'].split()[0])) for r in windows if r['category']=='repeat']
    ids = {(w['scan'],j) for w in doubles for j in w['ids'].split()}
    for r in windows+nearby:
        r['overlaps_repeat'] = int(any((r['scan'],j) in ids for j in r['ink'].split()))
    save('starts.tsv', singles)
    save('doubles.tsv', doubles)
    save('windows.tsv', windows)
    save('nearby.tsv', nearby)
    print('Single starts by row and tail ink count', Counter((r['kind'],r['tail_ink_counts']) for r in singles))
    print('Repeated starts by row and tail ink count', Counter((r['kind'],r['tail_ink_counts']) for r in doubles))
    print('Tentative single, double', sum(r['tentative'] for r in singles),sum(r['tentative'] for r in doubles))
    print('Windows by row and eligibility', Counter((r['kind'],r['eligible']) for r in windows))
    print('Expanded unique centres',sum(r['margin']>0 for r in doubles))
    for name,rows in [
            ('adjacent',[r for r in nearby if not r['intervening']]),
            ('near (1 to 4 sites)',[r for r in nearby if 1<=r['intervening']<=4 and not r['overlaps_repeat']]),
            ('any separated',[r for r in nearby if r['intervening'] and not r['overlaps_repeat']])]:
        print(name,len(rows),'median larger flank',median(max(r['L'],r['R']) for r in rows),
              'median absolute difference',median(abs(r['L']-r['R']) for r in rows))
        if name != 'adjacent':
            differences = []
            for rep in nearby:
                donors = [r for r in rows if group(r)==group(rep)]
                if rep['intervening'] or not donors:
                    continue
                differences.append(max(rep['L'],rep['R'])-median(max(r['L'],r['R']) for r in donors))
            print('Covered repeats',len(differences),'median difference in larger flank',median(differences))
    return [r for r in windows if r['eligible']]


def join(seq):
    return ' '.join(map(str,seq))


def field(a,k):
    return join(m[k] or '-' for m in a)


def group(r):
    return r['scan'],r['panel']


def summary(windows):
    reps = [r for r in windows if r['category']=='repeat']
    controls = [r for r in windows if not r['overlaps_repeat']]
    print('Same-segment repeats, panels, scans', len(reps),len(set(map(group,reps))),len(set(r['scan'] for r in reps)))
    print('Donors removed through overlap', len(windows)-len(reps)-len(controls))
    save('repeats.tsv',reps)
    classes = {
        'repeat':reps,
        'all':controls,
        **{k:[w for w in controls if w['category']==k] for k in ['left_changed','right_changed','both_changed']},
        'last_slants_only':[w for w in controls if w['category']=='right_changed' and w['sites'].split()[-1].startswith('G13.')],
    }
    out = []
    matched = []
    for tag in ['', 'parts_', 'mid_']:
        for name,rows in classes.items():
            col = tag+'C'
            margin = tag+'margin'
            report = dict(boxes=tag[:-1] or 'whole',category=name,n=len(rows),
                          unique=sum(w[margin]>0 for w in rows),ties=sum(w[margin]==0 for w in rows),
                          min_C=min(w[col] for w in rows),med_C=median(w[col] for w in rows),
                          med_margin=median(w[margin] for w in rows),max_C=max(w[col] for w in rows))
            tested = []
            if name!='repeat':
                for w in reps:
                    donors = [r for r in rows if group(w)==group(r)]
                    if not donors:
                        continue
                    flank = w[col]-w[margin]
                    result = dict(boxes=report['boxes'], category=name, scan=w['scan'],start=w['ink'].split()[0],
                                  central=w[col],max_flank=flank,donors=len(donors),
                                  wider=sum(r[col]>flank for r in donors),
                                  rank=mean((w[col]>r[col])+.5*(w[col]==r[col]) for r in donors),
                                  central_minus_median=w[col]-median(r[col] for r in donors),
                                  donor_centres=join(r[col] for r in donors),
                                  donor_G13=join(r['ink'].split()[1] for r in donors))
                    tested.append(result)
                    matched.append(result)
            if name!='repeat':
                report.update(covered=len(tested),projected=round(mean(t['wider']/t['donors'] for t in tested),4) if tested else '',
                              mean_rank=round(mean(t['rank'] for t in tested),4) if tested else '',
                              med_difference=median(t['central_minus_median'] for t in tested) if tested else '')
            else:
                report.update(covered='',projected='',mean_rank='',med_difference='')
            out.append(report)
    save('comparison.tsv',out)
    save('matched.tsv',matched)


def pairing(windows):
    # Under random pairing of outer contexts, each panel contributes a hypergeometric count.
    dist = [1.]
    observed = 0
    panels = []
    for (scan,panel),ww in groupby(sorted(windows,key=group),group):
        rows = list(ww)
        n = len(rows)
        x = sum(r['category'] in ['repeat','right_changed'] for r in rows)
        y = sum(r['category'] in ['repeat','left_changed'] for r in rows)
        both = sum(r['category']=='repeat' for r in rows)
        panels.append(dict(scan=scan,panel=panel,n=n,left=x,right=y,both=both,expected=x*y/n))
        observed += both
        probs = [comb(x,k)*comb(n-x,y-k)/comb(n,y) for k in range(min(x,y)+1)]
        updated = [0.]*(len(dist)+len(probs)-1)
        for i,v in enumerate(dist):
            for j,u in enumerate(probs):
                updated[i+j] += v*u
        dist = updated
    assert abs(sum(dist)-1.)<1e-8
    print('Pairing observed, expected, fixed observed, upper tail under exchangeability',observed,
          round(sum(i*v for i,v in enumerate(dist)),3),
          sum(r['both'] for r in panels if r['n'] in (r['left'],r['right'])),
          round(sum(dist[observed:]),5))
    save('panels.tsv',panels)


if __name__ == '__main__':
    data = gather()
    summary(data)
    pairing(data)

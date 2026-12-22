"""Recount physical sites independently from readings.js. Run using Python 3."""
import csv
import hashlib
import json
from collections import Counter
from itertools import groupby
from pathlib import Path

OUT = Path(__file__).resolve().parent
BOOK = OUT.parents[2]
ROOT = BOOK.parents[1]
READINGS = BOOK / 'readings.js'
SOURCES = OUT.parent / 'sources.tsv'
# Reserve intervals from evidence/model.py. No dependency on its site logic.
RESERVE = {n for a, b in ((37,40),(73,76),(101,104),(119,120),(131,132),
                          (145,148),(167,168),(175,176),(191,192),(199,200))
           for n in range(a, b+1)}
SKIP = {128,129,130,132,156,164,165,171,179,181}
TARGET = {'A':'G75', 'B':'G64'}


def write(name, rows):
    with (OUT/name).open('w') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def site(parts):
    firm = all(p[1] != '?' and not p[4] for p in parts)
    box = [fn(p[5][i] for p in parts) for i, fn in enumerate([min,min,max,max])]
    return parts[0][0], '+'.join(p[1] for p in parts) if firm else '?', box


def cases():
    with SOURCES.open() as stream:
        excluded = SKIP | {int(v['order']) for v in csv.DictReader(stream, delimiter='\t')}
    pages = json.loads(READINGS.read_text().split('=',1)[1].strip().rstrip(';'))['pages']
    for page in pages:
        scan = page['scan']
        if scan in excluded:
            continue
        split = 'reserve' if scan in RESERVE else 'development'
        cursor = 0
        for number, kind, runs in page['lines']:
            flags = page['divisions'][cursor:cursor+len(runs)]
            cursor += len(runs)
            if kind!='line' or number in page.get('detachedRows',[]) or 'inside' in flags:
                continue
            for seg, block in groupby(runs, key=lambda run:run[1]):
                marks = [p for run in block for p in run[5]]
                positions = [site(list(parts)) for ink, parts in groupby(marks, key=lambda p:p[0])]
                assert len(positions) == len(set(p[0] for p in marks))
                for i in range(len(positions)-3):
                    a,b,x,y = positions[i:i+4]
                    if a[1]!='G296' or b[1]!='G296' or y[1]=='?':
                        continue
                    d = y[2][0]-x[2][2]
                    rule = 'A' if d>=20 else 'B' if d<=6 and y[1]=='G75' else ''
                    yield dict(split=split,scan=scan,folio=page['label'],row=number,segment=seg,
                               first=a[0],second=b[0],x=x[0],y=y[0],xcode=x[1],ycode=y[1],
                               xbox=' '.join(map(str,x[2])),ybox=' '.join(map(str,y[2])),
                               gap=d,rule=rule,local=str(ROOT/page['source']),yale=page['yale'])
        assert cursor == len(page['divisions'])


def main():
    all_rows = list(cases())
    write('cases.tsv',all_rows)
    counts, guesses = [], []
    for split in ('development','reserve'):
        for rule,target in TARGET.items():
            base = [r for r in all_rows if r['split']==split and (rule=='A' or r['ycode']=='G75')]
            for use_gap in (False,True):
                rows = [r for r in base if not use_gap or r['rule']==rule]
                freq = Counter(r['xcode'] for r in rows if r['xcode']!='?')
                n = sum(freq.values())
                key = dict(split=split,rule=rule,spacing=int(use_gap))
                counts.append(dict(**key,target=target,firm=n,correct=freq[target],
                                   open=len(rows)-n,firm_scans=len({r['scan'] for r in rows if r['xcode']!='?'})))
                for code,k in freq.most_common():
                    guesses.append(dict(**key,guess=code,correct=k,firm=n))
    write('summary.tsv',counts)
    write('guesses.tsv',guesses)
    write('inputs.tsv',[dict(local=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest())
                        for p in (READINGS,SOURCES,BOOK/'evidence/model.py')])
    print((OUT/'summary.tsv').read_text())
    for r in all_rows:
        if r['split']=='reserve' and r['xcode']=='?' and r['rule']:
            print(r)


if __name__=='__main__':
    main()

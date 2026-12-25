"""Look up four spatially fixed labels as complete runs anywhere in four blocks."""
import csv
import json
import subprocess
from collections import defaultdict, Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
A = HERE.parents[2]
BOOK = A / 'parallel'
CUR = A / 'dictionary/10-review/visual/symbols/current'
def read(path, sep='\t'):
    with path.open() as f:
        yield from csv.DictReader(f, delimiter=sep)

def small(name):
    for r in read(CUR/name):
        if int(r['scan'])>158:break
        if int(r['scan']) in {156,158}:yield r

def save(name, cols, rows):
    with (HERE/name).open('w',newline='') as f:
        out=csv.writer(f, delimiter='\t',lineterminator='\n')
        out.writerow(cols.split())
        out.writerows(rows)

words={int(r['word']):r for r in small('words.tsv')}
positions=iter(small('locations.tsv'))
held={int(r['ink']) for r in small('held.tsv')}
outside={int(r['ink']) for r in read(BOOK/'outside.csv',',')}
codes={r['code'] for r in read(CUR/'key.tsv')}
runs=defaultdict(list)
with subprocess.Popen(['node',BOOK/'inventory.cjs','156','158'],stdout=subprocess.PIPE) as p:
    for s in p.stdout:
        m=json.loads(s)
        row=next(positions)
        w=m['word']
        assert (int(row['ink']),row['code'],row['variant'],int(row['word']),row['status'],row['part'])==(
            m['id'],m['code'] or '',m['variant'] or '',w,m['status'],str(m['part'] or ''))
        assert not outside.intersection([m['id'],*m['aliases']])
        if words[w]['status']=='comparable':
            assert m['code'] in codes and not (m['feature'] or m['tentative'] or m['id'] in held)
        runs[w].append(m)
    assert p.wait()==0 and next(positions,None) is None

sides=('top','right','bottom','left')
def select(scan,panel,segs):
    opts=[w for w in runs if int(words[w]['scan'])==scan and int(words[w]['segment']) in segs]
    assert all(panel in m['panels'] for w in opts for m in runs[w])
    return opts

labels=[select(158,4,[s]) for s in (95,97,98,96)]
assert all(len(p)==1 for p in labels)
blocks=[select(156,1,range(i,j)) for i,j in [(70,75),(75,80),(80,86),(86,92)]]

def comparable(w):return words[w]['status']=='comparable'
def seq(w):
    assert comparable(w)
    return tuple(m['code'] for m in runs[w])

listing=[]
for sample,areas in [('diamond',labels),('reverse',blocks)]:
    for side,area in zip(sides,areas):
        for w in area:
            r=words[w]
            listing.append([sample,side,w,r['segment'],runs[w][0]['id'],runs[w][-1]['id'],r['box'],len(runs[w]),r['before'],r['after'],r['status']])
        print(sample,side,len(area),sum(map(comparable,area)))
save('areas.tsv','sample side run segment first last box positions before after status', listing)
hits={}
rows=[]
for i,(w,) in enumerate(labels):
    for j,block in enumerate(blocks):
        matches=[b for b in block if comparable(b) and comparable(w) and seq(w)==seq(b)]
        hits[i,j]=int(bool(matches)) if comparable(w) else None
        rows.append((sides[i],w,sides[j],sum(map(comparable,block)),len(matches) if comparable(w) else 'NA',' '.join(map(str,matches))))
        if matches:print('match',sides[i],sides[j],w,matches)
save('matches.tsv','diamond run block comparable_in_block count matching_runs',rows)
orders=[]
for sign in [1,-1]:
    for k in range(4):
        order=[(k+i*sign)%4 for i in range(4)]
        values=[hits[i,j] for i,j in enumerate(order)]
        orders.append([' '.join(sides[j] for j in order),*(('NA' if v is None else v) for v in values),sum(v for v in values if v is not None)])
save('orders.tsv','blocks_in_diamond_order top right bottom left matched',orders)
print('Most placements',max(r[-1] for r in orders))

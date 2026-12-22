"""Compare complete short inscriptions with the project's visual index, Python 3."""
from pathlib import Path
from collections import defaultdict, Counter
import csv
base = Path(__file__).resolve().parent

def read(path):
    with (base/path).open() as f:
        yield from csv.DictReader(f, delimiter='\t')

index = defaultdict(list)
for r in read('../bull-test/inventory.tsv'):
    if 127 <= int(r['scan']) <= 134:
        index[int(r['scan']), int(r['segment'])].append(r)
panels = {}
ring = []
byid = {r['run']:r for v in index.values() for r in v}

def unit(folio, kind, runs):
    valid = bool(runs) and all(not r['flags'] and '1' not in r['tentative'] and '?' not in r['signs'] for r in runs)
    return dict(subject=panels[folio], wheel=folio, kind=kind, runs=' '.join(r['run'] for r in runs),
                valid=int(valid), signs=' '.join(r['signs'] for r in runs),
                codes=' '.join(r['codes'] for r in runs), boxes=' / '.join(r['box'] for r in runs))

for r in read('../centres/rings.tsv'):
    panels[r['folio']]=r['sign']
    row=unit(r['folio'],'band'+r['band'],[byid[r['run']]])
    assert row['valid']==int(r['known'])
    ring.append(row)

figures=[]
for n,folio,intervals in [
    (127,'70v2',[(33,63)]),(128,'70v1',[(19,23),(25,34)]),(129,'71r',[(28,42)]),
    (131,'72v3',[(24,42),(60,71)]),(131,'72v2',[(104,121),(136,147)]),
    (132,'72v1',[(33,62)]),(133,'73r',[(26,55)]),(134,'73v',[(26,55)])]:
    for lo,hi in intervals:
        for i in range(lo,hi+1):
            if n==127 and i in (35,37): continue
            rows=index[n,i].copy()
            if n==127 and i in (34,36): rows+=index[n,i+1]
            if n==132 and i==56: rows+=index[n,156]
            assert rows
            figures.append(unit(folio,'figure',rows))

for r in read('../zodiac130/spaces.tsv'):
    folio=['71v','72r1','72r2','72r3'][int(r['panel'])-1]
    row=unit(folio,'figure',[byid[k] for k in r['refs'].split()])
    assert row['valid']==int(r['known']) and row['codes']==r['groups']
    figures.append(row)

def split(items, bysegment=False):
    for row in items:
        refs=defaultdict(list)
        for k in row['runs'].split():
            refs[k[:-2] if bysegment else k].append(byid[k])
        for runs in refs.values():
            yield unit(row['wheel'],'figure',runs)

def near(a,b):
    if len(a)>len(b): a,b=b,a
    if len(a)==len(b): return sum(x!=y for x,y in zip(a,b))<=1
    return len(a)+1==len(b) and any(a==b[:i]+b[i+1:] for i in range(len(b)))

def count(items, key='subject', fuzzy=False, details=False):
    data=[r for r in items if r['valid']]
    matches=defaultdict(list)
    for i,r in enumerate(data):
        a=r['codes'].split()
        for j,s in enumerate(data[:i]):
            b=s['codes'].split()
            if near(a,b) if fuzzy else a==b:
                matches[i].append(j)
                matches[j].append(i)
    print(key,'one edit' if fuzzy else 'exact','indexed, classified, distinct, across, within')
    for k in (['all']+list(dict.fromkeys(panels.values())) if details else ['all']):
        ix=[i for i,r in enumerate(data) if k=='all' or r['subject']==k]
        print(k,sum((k=='all' or r['subject']==k) and bool(r['runs']) for r in items),len(ix),
              len(set(data[i]['codes'] for i in ix)),
              *(sum(any((data[i][key]==data[j][key])==same for j in matches[i]) for i in ix) for same in (False,True)))
    if details:
        seen=defaultdict(set)
        for r in data: seen[r['codes']].add(r['subject'])
        for c in sorted(seen,key=lambda k:-len(seen[k]))[:4]:
            print(c,len(seen[c]),[r['runs'] for r in data if r['codes']==c])

figures.sort(key=lambda r:list(panels).index(r['wheel']))
assert not (set(k for r in figures for k in r['runs'].split()) & set(r['runs'] for r in ring))
with (base/'label_test.tsv').open('w') as f:
    out=csv.DictWriter(f,fieldnames=figures[0].keys(),delimiter='\t',lineterminator='\n')
    out.writeheader()
    out.writerows(figures+ring)
for name,items in [('figure',figures),('figure segment',list(split(figures,True))),
                   ('figure run',list(split(figures))),('ring run',ring),
                   ('figure single run',[r for r in figures if len(r['runs'].split())==1]),
                   ('independent spaces',[r for r in figures if r['runs'].startswith('130')])]:
    print(name)
    count(items,details=name=='figure')
    count(items,'wheel')
    if name=='figure': count(items,fuzzy=True)

# Follow-up. A repeated list predicts multiple partners on the same other sign.
from itertools import combinations
def overlap(left,right,test):
    links={i:[j for j,b in enumerate(right) if test(a,b)] for i,a in enumerate(left)}
    owner={}
    def augment(i,seen):
        for j in links[i]:
            if j in seen: continue
            seen.add(j)
            if j not in owner or augment(owner[j],seen):
                owner[j]=i
                return True
        return False
    return sum(augment(i,set()) for i in links)
groups=defaultdict(list)
for r in figures:
    if r['valid']: groups[r['subject']].append(r['codes'].split())
for test in (lambda a,b:a==b,near):
    results=[(overlap(groups[a],groups[b],test),min(len(groups[a]),len(groups[b])),a,b) for a,b in combinations(groups,2)]
    print(Counter(r[0] for r in results),max(results),max(results,key=lambda r:r[0]/r[1]))
    print([r for r in results if r[0]*2>=r[1]])

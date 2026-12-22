"""Reconstruct the buckets independently, without loading pixels."""
import csv, hashlib
from pathlib import Path
here = Path(__file__).resolve().parent
coord = here.parent/'coordination'
root = here.parents[2]
def rows(path):
    with (root/path).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
for item in (coord/'partition.sha256').read_text().splitlines():
    sha,name=item.split()
    assert digest(coord/name)==sha
old=rows('analysis/reconstruction/10-checks/split.csv')
s=rows(coord/'split.csv')
v=rows('index.csv')
assert len(s)==len(old)==len(v)==len(set(r['image_id'] for r in v))==213
assert {int(r['order']) for r in v}=={int(r['scan']) for r in s}==set(range(1,214))
assert {(r['scan'],r['group']) for r in old}=={(r['scan'],r['group']) for r in s}
excl={51,93,114,130,142,145,147,157,159,203}
excl.update(int(r['scan']) for r in old if r['split']=='test')
for f in ['pilot','reserve']:
    excl.update(int(r['scan']) for r in rows('analysis/ink-pilot/'+f+'.csv'))
group={}
for r in sorted(old,key=lambda r:int(r['scan'])):
    group.setdefault(r['group'],[]).append(int(r['scan']))
chosen={'G133','G167'}
assert group['G133']==[133,134] and group['G167']==list(range(167,173))
for lo,hi,k in [(5,60,4),(61,104,3),(105,120,1),(135,152,2),(185,204,2)]:
    eligible=[g for g,ns in group.items() if len(ns)==2 and lo<=ns[0] and ns[1]<=hi and not excl.intersection(ns)]
    for j in range(k):
        part=eligible[j*len(eligible)//k:(j+1)*len(eligible)//k]
        winner=min(part,key=lambda g:hashlib.sha256(b'MS408-dictionary-v1:'+g.encode()).hexdigest())
        assert group[winner][1]==group[winner][0]+1
        chosen.add(winner)
        print(lo,hi,j,part,winner)
for r in s:
    assert r['split']==('reserve' if r['group'] in chosen else 'development')
panels=rows('inventory/panels.csv')
assert len(panels)==244
for kind,n,m in [('development',181,210),('reserve',32,34)]:
    ids={r['scan'] for r in s if r['split']==kind}
    tab=rows(coord/(kind+'.csv'))
    assert len(ids)==n and len(tab)==m and {r['scan'] for r in tab}==ids
    assert tab==[{key:r[key] for key in tab[0]} for r in panels if r['scan'] in ids]
    print(kind,n,m)
    if kind=='reserve':
        for r in v:
            if r['order'] in ids:
                assert digest(root/r['file'])==r['sha256']
print('All locked files, group identities, allocations, panel projections and reserve TIFF hashes agree.')

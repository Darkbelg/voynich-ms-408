from pathlib import Path
from collections import Counter
import csv
rows=lambda f:list(csv.DictReader(open(f),delimiter='\t'))
sources={r['order']:r for r in csv.DictReader(open('../../../../index.csv')) if 127<=int(r['order'])<=132}
orig={(r['scan'],r['box']):r for r in csv.DictReader(open('../../08-concordance/mapping/groups.csv')) if r['scan'] in sources}
ed=rows('edits.tsv');sites=rows('sites.tsv');entries=rows('entries.tsv');rev=rows('review.tsv')
assert len(rev)==6 and set(sources)=={r['scan'] for r in rev}
for t,h in [(ed,'scan action replaces x0 y0 x1 y1 turn visible caution'),(sites,'entry scan x0 y0 x1 y1 turn role visible neighbours position illustration caution'),(entries,'id title form function rival support against next'),(rev,'scan checked outstanding')]:
 assert all(list(r)==h.split() and all(r.values()) for r in t)
assert set(r['entry'] for r in sites)==set(r['id'] for r in entries)
assert min(Counter(r['entry'] for r in sites).values())>=2
assert all(r['role'] in ['example','variant','counter','uncertain'] for r in sites)
box=lambda r:tuple(int(r[k]) for k in ('x0','y0','x1','y1'))
for r in ed+sites:
 a,b,c,d=box(r);s=sources[r['scan']]
 assert 0<=a<c<=int(s['width']) and 0<=b<d<=int(s['height']) and int(r['turn']) in (0,90,180,270),r
assert len(set((r['scan'],box(r)) for r in sites))==len(sites)
for n in sources:
 e=[r for r in ed if r['scan']==n]; old=[k[1] for k in orig if k[0]==n];new=[r for r in e if r['action']=='draw'];gone=[r for r in e if r['action']=='exclude']
 assert len(e)==len(new)+len(gone)
 keys=[v for r in e for v in r['replaces'].split() if v!='-']
 assert set(keys)<=set(old),(n,set(keys)-set(old))
 assert all(box(orig[n,r['replaces']])==box(r) and keys.count(r['replaces'])==1 for r in gone)
 print(n,len(old),len(e),len(new),sum(r['replaces']=='-' for r in new),len(gone),len(old)-len(set(keys))+len(new),'split IDs', [x for x,v in Counter(keys).items() if v>1])

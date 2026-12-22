"""Audit extraction against inventory.cjs. Count even the one-anchor possibilities separately."""
from base import *
from itertools import groupby
from collections import Counter
import subprocess,json
data=list(rows(here/'register.tsv'))
alt=list(rows(here/'alternatives.tsv'))
queries={r['label_id']:r for r in rows(here/'queries.tsv')}
assert len(data)==238
assert len(list(rows(here/'large.tsv')))==238
assert all(set(r['alternatives'].split())<=queries.keys() for r in data)
for r in data+alt:
    assert (here/r['file']).exists()
    if r['label_id'] and r.get('role')!='excluded':assert queries[r['label_id']]['ink']==r['ink']
    for w in r['words'].split():assert wk[w]['scan']==r['scan']
assert all(r['code'] in {k['code'] for k in rows(current/'key.tsv')} for r in rows(here/'positions.tsv') if r['code'])
outside={r['ink'] for r in rows(ana/'parallel/outside.csv')}
used={r['ink'] for r in rows(here/'positions.tsv')}
assert not (used & outside)
raw=subprocess.check_output(['node',str(ana/'parallel/inventory.cjs'),'--mode','forms',*scans])
seen=[]
for line in raw.splitlines():
    l=json.loads(line)
    if str(l['id']) in used:seen.append((str(l['word']),str(l['id']),l['code'] or '',join(l['box'])))
assert Counter(seen)==Counter((r['word'],r['ink'],r['code'],r['box']) for r in rows(here/'positions.tsv'))
fragments=[q for q in queries.values() if q['search']=='insufficient']
for q in fragments:
    a=q['codes'].split()
    if a.count('?')==len(a):
        q['hits']='no assigned sign'
        continue
    idx=next(i for i,c in enumerate(a) if c!='?')
    q['hits']=0
    q['anchor']=a[idx]
    q['index']=idx
for _,group in groupby(rows(current/'locations.tsv'),key=lambda l:(l['scan'],l['segment'])):
    line=list(group)
    for q in fragments:
        if 'index' not in q:continue
        n=len(q['codes'].split())
        for j in range(len(line)-n+1):
            if line[j+q['index']]['code']!=q['anchor']:continue
            if line[j]['ink']==q['ink'].split()[0]:continue
            if all(l['code'] and l['panels']==line[j]['panels'] for l in line[j:j+n]):q['hits']+=1
save('fragments.tsv',[{k:r[k] for k in ('label_id','drawings','ink','codes','hits')} for r in fragments])
print('All queried source positions verified',len(used))

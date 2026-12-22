"""One release check for scope, joins, exclusions, geometry and score output."""
import hashlib
from collections import Counter
import numpy as np
from PIL import Image
from build_index import A,B,C,HERE,THREE,rows,table,contrast,sample
from joins import D
from locate import locate
from retrieve import Index

# Verify the specific upstream data read here against the deposited manifests.
for root,names in [(A,['regions.csv','repeats.csv']),(B,['sources.jsonl','regions.jsonl','sites.jsonl',
    'traces.tsv.gz','observations.jsonl','comparisons.jsonl']),(C,['relations.jsonl','close.jsonl','exceptions.jsonl'])]:
    hashes={p:h for h,p in (line.split(maxsplit=1) for line in (root.parent/'development.sha256').read_text().splitlines())}
    for name in names:
        assert hashlib.sha256((root/name).read_bytes()).hexdigest()==hashes['development/'+name],name

scans={int(r['scan']) for r in table(HERE.parent/'coordination/development.csv')}
src={r['scan']:r for r in rows(B/'sources.jsonl')}
assert len(scans)==181 and scans==src.keys()
idx=Index(D)
losses={r['scan']:r['ranked_pool'] for r in rows(D/'losses.jsonl')}
assert set(losses)==scans
assert len(idx.pos)==sum(losses.values())==702910
counts=Counter()
pool=Counter()
repeats={r['id'] for r in table(A/'repeats.csv')}
assert len(repeats)==22
for i,line in enumerate(idx.data):
    r=line.split('\t')
    scan=int(r[1])
    assert src[scan]['yale_id']==r[2]
    counts[r[4]]+=1
    if not r[-2] and r[0] not in idx.padding:
        assert r[3] not in repeats and '-spiral-' not in r[0] and r[13]!=''
        pool[scan]+=1
assert all(pool[k]==v for k,v in losses.items())
assert counts==Counter({'cell':176338,'1':257541,'2':246422,'3':235797,'site':229})
assert len(list(rows(D/'evidence.jsonl')))==229+55
assert sum(1 for r in rows(D/'cells.jsonl'))==counts['cell']
assert idx.get('t02-s027-003-1152-0')['block']=='white-margin'
assert 'b-s014-001-0-116@58+3' in {r['id'] for r in locate(D,14,[606,428,687,512])}

# Recover pixels on a box, full ring, sector and alternate spiral by their stored views.
tested=set()
for r in rows(C/'relations.jsonl'):
    kind='arc' if r['kind']=='ring' and r['u_trim']==54 else r['kind']
    if kind in tested or not r['lines'] or not r['lines'][0]['body']:
        continue
    line=r['lines'][0]
    key=line['id']+'@'+str(line['body'][0]['u'][0])+'+1'
    h=idx.get(key)
    assert h['box']==line['body'][0]['box']
    with Image.open(THREE/r['view']) as original:
        assert sample(contrast(original),h['rect'])==idx.raw[h['offset']].tobytes()
    tested.add(kind)
assert tested=={'arc','ring','box','spiral'}

occ={r['id']:r for r in rows(D/'occurrences.jsonl')}
for k,r in occ.items():
    h=idx.get(k)
    assert r['box']==h['box'] and r['image_id']==src[r['scan']]['yale_id']
    assert (D/r['source']).resolve()==(HERE.parents[2]/src[r['scan']]['source']).resolve()
    assert (D/r['source']).is_file()
    assert set(r['alternatives'])<=occ.keys()
    if 'guide' in r:
        assert len(r['gaps'])==int(r['scale'])-1
edges=list(rows(D/'matches.jsonl'))
assert len(edges)==281
for e in edges:
    assert e['query_id'] in occ
    for hit in e['hits']:
        assert hit['id'] in occ
        for note in hit.get('notes',[]):
            assert (D/note).is_file()
results=list(rows(D/'ranked.jsonl'))
assert len(results)==283
for r in results:
    groups={idx.groups[r['query']['scan']]}
    assert len(r['hits'])==5
    for hit in r['hits']:
        assert not idx.get(hit['id'])['block']
        groups.add(idx.groups[hit['scan']])
    assert len(groups)==6
assert [r['query_angle'] for r in results if r['query_id']=='external-14']==[0,180]
assert idx.rank(dict(id='blank',scan=14),np.zeros(256),1,5)['status']=='flat'
print('Development gate passed',counts,len(pool),'candidate scans',len(occ),'viewer locations',len(results),'raw query views',tested)

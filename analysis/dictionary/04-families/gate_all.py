"""One integration check. Doesn't rerun development or validation searches."""
import hashlib
from collections import Counter,defaultdict
from PIL import Image
from combine import HERE, E, L, R, D, OUT, THREE, rows, table, sample, contrast
from locate import locate
from retrieve import Index

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def verified(folder,manifest,needed=None):
    hashes={p:h for h,p in (line.split(maxsplit=1) for line in (folder/manifest).read_text().splitlines())}
    for path in needed or hashes:
        assert digest(folder/path)==hashes[path],path

def prefix(name):
    with (D/name).open('rb') as previous,(OUT/name).open('rb') as current:
        for chunk in iter(lambda:previous.read(1024*1024),b''):
            assert current.read(len(chunk))==chunk,name

def gate():
    assert digest(HERE/'development.sha256')=='49a2f5310ac016110753ce125e281492c46fb23220739d54fffe537633df1b69'
    assert digest(E.parent/'extension.sha256')=='7591682a0e2f2374d1683fbb3b4cec21f4f11458c2e7231ad94fa5c9e21dd9de'
    verified(HERE,'development.sha256')
    verified(E.parent,'extension.sha256')
    verified(R.parent,'all.sha256')
    verified(L.parent,'all.sha256',['all/'+p+'.csv' for p in ('scans','regions','repeats','physical-repeats','arcs','rings')])
    verified(HERE.parent/'05-validation','private/returns.sha256')
    for f in ('catalogue.tsv','grid.u8','padding.tsv','losses.jsonl','coverage.jsonl','cells.jsonl',
              'evidence.jsonl','matches.jsonl','occurrences.jsonl','reviews.jsonl'):
        prefix(f)

    scans={int(s['scan']):s for s in table(L/'scans.csv')}
    new={r['scan'] for r in rows(E/'sources.jsonl')}
    layout={s['id']:s for s in table(L/'regions.csv')}
    add={s['parent_ids'][0]:s for s in rows(OUT/'regions.jsonl')}
    assert len(scans)==213 and len(new)==32 and len(layout)==2400 and len(add)==329
    assert {k for k,r in add.items() if r.get('clipped_alternative')}=={'s133-004','s134-001'}
    repeat={r['id']:r['related'] for r in table(L/'repeats.csv')}
    assert len(repeat)==27 and sum(x=='s157-005' for x in repeat.values())==10
    assert add['s169-006']['reference_blocks']==['s168-006','s168-007','s168-008']
    assert add['s171-001']['reference_blocks']==['s170-008','s170-009']
    for k in ('s168-009','s170-001','s172-007'):
        assert add[k]['reference_blocks']==['s157-005']
    for s in rows(E/'visibility.jsonl'):
        assert add[s['parent_id']]['state']==s['state']
    assert sum(r['state']=='obscured' for r in add.values())==7
    warn={r['id'] for r in rows(E/'trace-warnings.jsonl')}|{r['site_id'] for r in rows(E/'site-warnings.jsonl')}
    assert len(warn)==420
    idx=Index(OUT)
    stats=defaultdict(Counter)
    padding=defaultdict(Counter)
    counts=Counter()
    for line in idx.data:
        key,scan,im,parent,scale,*tail=line.split('\t')
        scan=int(scan)
        assert im==scans[scan]['image_id']
        flags,block=tail[-3:-1]
        stats[scan]['total']+=1
        stats[scan]['scale_'+scale]+=1
        stats[scan][block or 'available']+=1
        if key in idx.padding:
            assert not block
            padding[scan][scale]+=1
        if not block:
            assert parent not in repeat and layout[parent]['state']=='inspected'
            assert 'obscured' not in flags and 'occlusion-risk' not in flags
        if 'obscured-envelope' in flags:
            warn.remove(key)
        if 'occlusion-risk' in flags and scale=='1':
            counts['risk']+=1
        if scan in new:
            assert parent in add
            for flag in flags.split(','):
                counts[flag]+=1
    assert not warn and counts['risk']==522
    coverage={s['scan']:s for s in rows(OUT/'coverage.jsonl')}
    losses={s['scan']:s for s in rows(OUT/'losses.jsonl')}
    assert stats.keys()==coverage.keys()==losses.keys()==scans.keys()
    for scan,c in stats.items():
        assert all(coverage[scan][k]==v for k,v in c.items())
        assert dict(padding[scan])==losses[scan]['padding']
        assert c['available']-sum(padding[scan].values())==losses[scan]['ranked_pool']
    assert len(idx.pos)==sum(s['ranked_pool'] for s in losses.values())==814730
    assert len(idx.data)==1075195
    assert sum(1 for _ in rows(OUT/'cells.jsonl'))==204233
    sites={r['id'] for r in rows(OUT/'evidence.jsonl') if 'observations' in r}
    intervals={r['id'] for r in rows(OUT/'evidence.jsonl') if 'interval' in r}
    assert len(sites)==281 and len(intervals)==152 and intervals=={r['id'] for r in rows(R/'close.jsonl')}
    assert len(list(rows(R/'exceptions.jsonl')))==19

    # Compare raw stored bytes against original turned views including sector offsets.
    seen=set()
    for row in rows(OUT/'additional-ranked.jsonl'):
        for h in row['hits']:
            assert not idx.get(h['id'])['block']
        assert len({idx.groups[h['scan']] for h in [row['query'],*row['hits']]})==6
    for line in idx.data:
        key,n,_,parent,scale,*tail=line.split('\t')
        if parent in ('s010-001','s133-012','s134-011','s134-012') and scale in ('cell','3') and not tail[-2]:
            if (parent,scale) in seen:
                continue
            h=idx.get(key)
            with Image.open(THREE/add[parent]['view']) as original:
                assert sample(contrast(original),h['rect'])==idx.raw[h['offset']].tobytes()
            seen.add((parent,scale))
    assert len(seen)==8,seen
    assert 'b-s010-001-0-340@28+3' in {r['id'] for r in locate(OUT,10,[714,700,813,727])}

    compact={r['id']:r for r in rows(OUT/'occurrences.jsonl')}
    assert sites<=compact.keys()
    for key,r in compact.items():
        h=idx.get(key)
        assert (OUT/r['source']).resolve()==(L.parent/scans[h['scan']]['source']).resolve()
        assert (OUT/r['source']).is_file()
        assert r['parents']==[h['parent']] and r['box']==h['box'] and r['rect']==h['rect']
        assert set(r['alternatives'])<=compact.keys()
    reviews={(r['query'],r['turn'],r['scan']):r for r in rows(OUT/'reviews.jsonl')}
    n=Counter()
    for q in rows(OUT/'matches.jsonl'):
        key=q['query_id']
        assert key in compact
        n[q['status']]+=1
        assert q['status']!='withheld' or not q['hits']
        if key=='f044-1078-976':
            assert q['status']=='withheld'
        for i,h in enumerate(q['hits'],1):
            t=compact[h['id']]
            assert not idx.get(h['id'])['block'] and i==h['rank']
            n['hits']+=1
            if 'notes' in h:
                check=reviews.pop((key,q['turn'],t['scan']))
                assert check['state']==h['status'] and check['detail']==h['detail']
                assert all((OUT/p).is_file() for p in h['notes'])
                n['checked']+=1
    assert not reviews
    print('Combined check passed',len(compact),n,counts)

if __name__=='__main__':
    gate()

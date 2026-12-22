"""03 after scoring. Apply unchanged extract.analyze to the outstanding layout only."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from extract import ROOT, table, assignments, analyze, outstanding

LAYOUT = ROOT / 'all'
OUTPUT = Path('reserve')
ALL = Path('all')
COORD = Path('../coordination')


def locked_inputs():
    assert Path('../05-validation/scored.md').is_file() and (ROOT/'all-ready.md').is_file()
    for line in Path('development.sha256').read_text().splitlines():
        digest, name = line.split('  ',1)
        assert sha256(Path(name).read_bytes()).hexdigest()==digest, name
    for line in (COORD/'partition.sha256').read_text().splitlines():
        digest, name = line.split()
        if name=='reserve.csv':
            assert sha256((COORD/name).read_bytes()).hexdigest()==digest
    new={int(r['scan']) for r in table(COORD,'reserve')}
    assert len(new)==32 and not new.intersection(assignments())
    return new


def rect(row):
    return [int(row[k]) for k in ('x0','y0','x1','y1')]


def intersects(a,b):
    return (
        a[0]<b[2] and b[0]<a[2] and a[1]<b[3] and b[1]<a[3])


def save(name,rows):
    (OUTPUT/name).write_text(''.join(json.dumps(r,separators=(',',':'))+'\n' for r in rows))


def combine(name):
    (ALL/name).write_bytes((Path('development')/name).read_bytes()+(OUTPUT/name).read_bytes())


def extract_new():
    new=locked_inputs()
    scans=[r for r in table(LAYOUT,'scans') if int(r['scan']) in new]
    regions=[r for r in table(LAYOUT,'regions') if int(r['scan']) in new]
    assert not outstanding(new,scans,regions,[])[0]
    rings={r['id']:r for r in table(LAYOUT,'rings')}
    arcs={r['parent_id']:r for r in table(LAYOUT,'arcs')}
    refs={r['id']:r['related'] for r in table(LAYOUT,'repeats')}
    extra={'s169-006':['s168-007','s168-008'],'s171-001':['s170-009']}
    footprints=table(LAYOUT,'coverage')
    coverage=[]
    with (OUTPUT/'relations.jsonl').open('w') as stream:
        for s in scans:
            n=int(s['scan'])
            W,H=int(s['width']),int(s['height'])
            owners=np.zeros((H,W),dtype=np.int32)
            index=[None]
            fields=dict(scan=n,image_id=s['image_id'],method='01 layout only outside released views',
                        parent_id=s['id'],box=[0,0,W,H],panel=s['panel'],state='unexamined',
                        reason='Frame default for 03 boundary work, see region and reader exceptions',
                        evidence=[str(ROOT/s['source']),str(ROOT/s['overlay'])])
            coverage.append(fields)
            batch=[r for r in regions if r['parent_id']==s['id']]
            batch.sort(key=lambda r:(bool(r['duplicate']),r['id']))
            obscured={r['id']:rect(r) for r in batch if r['state']=='obscured'}
            tiles=[r for r in footprints if int(r['scan'])==n]
            assert sum((int(r['x1'])-int(r['x0']))*(int(r['y1'])-int(r['y0'])) for r in tiles)==W*H
            for r in batch:
                key=r['id']
                record=analyze(r,(W,H),rings,owners,index,refs)
                # Provenance and review warnings only. Do not change any cut, score or mask.
                if key in arcs:
                    record['clipped_alternative']=dict(arcs[key],view=str(ROOT/arcs[key]['view']))
                if key in refs:
                    record['reference_blocks']=[refs[key]]+extra.get(key,[])
                risks={i:b for i,b in obscured.items() if intersects(record['box'],b)}
                if risks:
                    record['obscured_sites']=risks
                    for line in record['lines']:
                        for p in line['body']:
                            if any(intersects(p['box'],b) for b in risks.values()):
                                p['flags'].append('occlusion-risk')
                stream.write(json.dumps(record,separators=(',',':'))+'\n')
                hidden=r['state']=='obscured'
                coverage.append(dict(fields,parent_id=key,panel=r['panel'],box=record['box'],
                    method='automatic '+record['kind']+' profiles',state='obscured' if hidden else 'unresolved',
                    reason='Underlying contact unknown' if hidden else 'Candidate extents only' if record['lines'] else 'No qualifying band',
                    evidence=[record['source'],record['view']],record=record['id'],layout_state=r['state'],
                    guides=len(record['lines']),outside=record['outside'],dark_pixels=record['dark_pixels']))
    assert outstanding(new,scans,regions,coverage)==([],[])
    save('coverage.jsonl',coverage)
    for name in ('relations.jsonl','coverage.jsonl'):
        combine(name)
    print(len(scans),'new scans',len(regions),'regions')
    print('No guide:',[r['parent_id'] for r in coverage if r.get('guides')==0])


if __name__=='__main__':
    extract_new()

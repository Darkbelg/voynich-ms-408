"""One release check for 03 integration. No retrieval or development rebuild."""
from collections import Counter
import math
from pathlib import Path
import numpy as np
from PIL import Image
from integrate_boundaries import LAYOUT,ALL,OUTPUT,COORD,rect,intersects
from extract import ROOT,table,outstanding
from spans import observations,spans


def gate():
    for name in ('relations','coverage','close','exceptions'):
        f=name+'.jsonl'
        assert (ALL/f).read_bytes()==(Path('development')/f).read_bytes()+(OUTPUT/f).read_bytes()
    scans=table(LAYOUT,'scans')
    regions=table(LAYOUT,'regions')
    expected={r['id']:r for r in regions}
    frames={int(s['scan']):(int(s['width']),int(s['height'])) for s in scans}
    assert len(frames)==213 and len(expected)==2400
    coverage=list(observations(ALL/'coverage.jsonl'))
    assert outstanding(frames,scans,regions,coverage)==([],[])
    new={int(r['scan']) for r in table(COORD,'reserve')}
    assert len(new)==32
    hidden={r['id'] for r in regions if r['state']=='obscured'}
    assert len(hidden)==7 and hidden=={r['parent_id'] for r in coverage if r['state']=='obscured'}
    rings={r['id']:r for r in table(LAYOUT,'rings')}
    arcs={r['parent_id']:r for r in table(LAYOUT,'arcs')}
    refs={r['id']:r['related'] for r in table(LAYOUT,'repeats')}
    assert len(refs)==27 and len(arcs)==2 and len(rings)==168
    actual={r['id']:r for r in observations(OUTPUT/'relations.jsonl')}
    assert len(actual)==329 and {r['scan'] for r in actual.values()}==new
    assert {r['parent_ids'][0] for r in actual.values()}=={k for k,r in expected.items() if int(r['scan']) in new}
    assert {r['parent_ids'][0] for r in actual.values() if not r['lines']}=={
        r['parent_ids'][0] for r in observations(OUTPUT/'exceptions.jsonl')}
    stats=Counter()
    def bounds(box,n):
        x,y,X,Y=box
        w,h=frames[n]
        assert 0<=x<X<=w and 0<=y<Y<=h,(n,box)
    ids=set()
    for r in actual.values():
        key=r['parent_ids'][0]
        parent=expected[key]
        assert (r['image_id'],r['state'],r['box'])==(parent['image_id'],parent['state'],rect(parent))
        assert r['repeat_of']==refs.get(key)
        assert r['ccw']==(float(parent['ccw']) if parent['ccw'] else None)
        assert Path(r['source']).is_file() and Path(r['view']).is_file()
        if key in refs:
            assert not list(spans(r)) and set(r['reference_blocks'])<=expected.keys()
        if key in arcs:
            assert r['kind']=='box' and Path(r['clipped_alternative']['view'])==ROOT/arcs[key]['view']
            assert Path(r['clipped_alternative']['view']).is_file()
        if key in rings:
            win=rings[key]
            assert Path(r['view'])==ROOT/win['view']
            offset=r['u_parent']
            assert offset==int(win['u_offset'])
            overlap=int(parent['overlap'])
            period=int(win['period'])
            if win['view']!=parent['view']:
                with Image.open(r['view']) as strip, Image.open(ROOT/parent['view']) as full:
                    cols=overlap+(np.arange(strip.width)+offset-overlap)%period
                    assert np.array_equal(np.asarray(strip),np.asarray(full)[:,cols])
                assert r['u_trim']==54 and not any(t['closed'] for t in r['lines'])
                stats['partial windows']+=1
            else:
                assert r['u_trim']==overlap and all(t['closed'] for t in r['lines'])
        stats['guides']+=len(r['lines'])
        stats[r['state']]+=1
        for line in r['lines']:
            assert line['id'] not in ids
            ids.add(line['id'])
            parts=line['body']
            assert len(line['between'])==len(parts)-1+int(line['closed'])
            stats['runs']+=len(parts)
            stats['intervals']+=len(line['between'])
            for p in parts:
                bounds(p['box'],r['scan'])
                has_risk=any(intersects(p['box'],b) for b in r.get('obscured_sites',{}).values())
                assert has_risk==('occlusion-risk' in p['flags'])
                stats['occlusion-risk']+=has_risk
                assert all(i in ids for i in p['overlaps'])
            for i,g in enumerate(line['between']):
                columns=parts[(i+1)%len(parts)]['u'][0]-parts[i]['u'][1]
                if i==len(parts)-1: columns+=int(rings[key]['period'])
                assert all(0<=c<=columns for c in g['cover'])
                assert math.isfinite(g['gap']) and 0<=g['gap']<=line['length']+.001
    assert stats['partial windows']==3
    assert all(actual['b-'+k]['repeat_of']=='s157-005' for k in ('s168-009','s170-001','s172-007'))
    assert len(actual['b-s169-006']['reference_blocks'])==3 and len(actual['b-s171-001']['reference_blocks'])==2
    notes=list(observations(OUTPUT/'close.jsonl'))
    assert {r['reader'] for r in notes}==set('klmnopqr') and len({r['id'] for r in notes})==len(notes)
    for r in notes:
        bounds(r['box'],r['scan'])
        assert all(Path(path).is_file() for path in r['evidence'])
        assert r['source_arc']>0 and r['columns']==r['edges'][1]-r['edges'][0]>0
    # Pixel-space distinction: retained high bridge and a wide unlinked opening nearby.
    row=actual['b-s197-001']
    groups={s['id']:s for s in spans(row,2,True)}
    linked=groups['b-s197-001-0-109@1150+2']['gaps'][0]
    assert linked['shared'] and abs(linked['gap']-10)<.01
    wide=groups['b-s197-001-0-109@1267+2']['gaps'][0]
    assert not wide['shared'] and 39<wide['gap']<41
    print('Release gate passed.',dict(stats),len(notes),'reader intervals')


if __name__=='__main__':
    gate()

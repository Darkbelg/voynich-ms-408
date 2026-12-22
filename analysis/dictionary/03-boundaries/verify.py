"""03 development gate. In 03-boundaries, run python3 -B verify.py."""
from collections import Counter
import math
from extract import ROOT,table,assignments,outstanding
from spans import Path,observations,spans


def gate():
    folder=ROOT/'development'
    scans=table(folder,'scans')
    sizes={int(s['scan']):(int(s['width']),int(s['height'])) for s in scans}
    regions=table(folder,'regions')
    expected={r['id']:r for r in regions}
    coverage=list(observations('development/coverage.jsonl'))
    assert outstanding(assignments(),scans,regions,coverage)==([],[])
    rings={r['id']:r for r in table(folder,'rings')}
    repeats={r['id']:r['related'] for r in table(folder,'repeats')}
    counted=set()
    ids=set()
    stats=Counter()
    empty=[]
    def check(box,n):
        x,y,X,Y=box
        W,H=sizes[n]
        assert 0<=x<X<=W and 0<=y<Y<=H,(box,n)
    for r in observations():
        key=r['parent_ids'][0]
        parent=expected[key]
        n=r['scan']
        assert r['image_id']==parent['image_id'] and n==int(parent['scan'])
        assert Path(r['source']).is_file() and Path(r['view']).is_file()
        if r['kind']!='spiral':
            assert key not in counted
            counted.add(key)
            assert r['repeat_of']==repeats.get(key)
            if key in rings:
                assert Path(r['view'])==ROOT/rings[key]['view']
                assert int(rings[key]['u_offset'])==r['u_parent']
            if key in repeats:
                assert not list(spans(r)) and repeats[key] in expected
        else:
            assert r['lines'] and not list(spans(r))
        if not r['lines']: empty.append(key)
        stats[r['kind']]+=1
        stats['cross']+=len(r['cross'])
        stats['dark']+=r['dark_pixels']
        stats['outside']+=r['outside']
        assert 0<=r['outside']<=r['dark_pixels']
        for line in r['lines']:
            assert line['id'] not in ids
            ids.add(line['id'])
            b=line['body']
            stats['guides']+=1
            stats['runs']+=len(b)
            stats['relations']+=len(line['between'])
            assert len(line['between'])==len(b)-1+int(line['closed'])
            last=-1
            for p in b:
                check(p['box'],n)
                a,z=p['u']
                assert last<=a<z and p['components']
                last=z
                assert all(i in ids for i in p['overlaps'])
                stats['linked_runs']+=bool(p['overlaps'])
            for i,g in enumerate(line['between']):
                columns=b[(i+1)%len(b)]['u'][0]-b[i]['u'][1]
                if i==len(b)-1:
                    columns+=int(rings[key]['period'])
                assert all(0<=c<=columns for c in g['cover'])
                assert math.isfinite(g['gap']) and 0<=g['gap']<=line['length']+.001
                stats['shared']+=bool(g['shared'])
                stats['filled_high']+=bool(columns and g['cover'][0]==columns)
                stats['filled_low']+=bool(columns and g['cover'][1]==columns)
        if key=='s121-004':
            pair=list(spans(r,2))[-1]
            assert pair['gaps'][0]['gap']==0 and 'mask-connected' in pair['flags']
            assert pair['box']==[1286,800,1305,812]
        if key=='s157-005':
            pair=next(t for t in spans(r,2) if t['id']=='b-s157-005-0-94@50+2')
            assert pair['gaps'][0]['gap']==8 and 'mask-connected' in pair['flags']
            assert pair['box'][1::2]==[3003,3027]
        if key=='s020-006':
            assert '2403' in r['cross'] and all('illustration' not in x['flags'] for x in spans(r))
            assert any('illustration' in x['flags'] for x in spans(r,2,True))
    assert counted==expected.keys()
    for row in coverage:
        assert all(Path(path).is_file() for path in row['evidence'])
    notes=list(observations('development/close.jsonl'))
    assert {r['reader'] for r in notes}==set('abcdefghij')
    for r in notes:
        check(r['box'],r['scan'])
        assert all(Path(path).is_file() for path in r['evidence'])
        assert r['source_arc']>0 and r['columns']>0
    print('Development gate passed')
    print(len(scans),'frames',len(counted),'views',len(repeats),'repeat links',len(notes),'reader intervals')
    print(dict(stats))
    print(len(empty),'without guides',','.join(empty))


if __name__=='__main__':
    gate()

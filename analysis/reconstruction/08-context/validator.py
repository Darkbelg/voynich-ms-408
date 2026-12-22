"""Evaluator-only CLI. Run in an isolated empty working directory with coverage.csv."""
from score import *
from cards import card
import sys
ROOT=Path(__file__).resolve().parent

def seal(names,path):
    with open(path,'x') as out:
        for name in names:
            print(sha(Path(name).read_bytes()),' '+str(name),file=out)

def check(path):
    base=Path(path).parent
    for line in Path(path).read_text().splitlines():
        digest,name=line.split('  ',1)
        assert sha((base/name).read_bytes())==digest,name

def inputs():
    source=rows('coverage.csv')
    allowed={int(r['scan']):r['group'] for r in rows(ROOT/'../10-checks/split.csv') if r['split']=='test'}
    assert len(source)==len(set(t['group'] for t in source))
    assert {t['group'] for t in source}==set(allowed.values())
    for s in source:
        scan=int(s['scan'])
        assert allowed[scan]==s['group'] and scan==min(k for k in allowed if allowed[k]==s['group'])
        if json.loads(s['boxes']):
            assert sha(Path(s['file']).read_bytes())==s['sha256']
    return sorted(source,key=lambda s:int(s['scan']))

def locate_all():
    paths=inputs()
    Path('loc').mkdir()
    records=[];tiles=[]
    for s in paths:
        boxes=json.loads(s['boxes'])
        if not boxes:continue
        im,w=masked(s['file'])
        for j,(l,t,r,b) in enumerate(boxes):
            assert 0<=l<r<=im.width and 0<=t<b<=im.height
            assert all(max(l,L)>=min(r,R) or max(t,T)>=min(b,B) for L,T,R,B in boxes[:j])
        for v in locate(im,w,boxes,int(s['scan']),s['group']):
            records.append(dict(n=len(records),**v))
            z=tile(im,v)
            tiles.append(z.crop((0,w//2,8*w,7*w//2)))
    if not records:raise SystemExit('No sites. Abstain.')
    save('candidates.csv',records)
    for i,z in enumerate(tiles):
        z.save(f'loc/{i:05d}.png')
    seal(['coverage.csv','candidates.csv',*sorted(Path('loc').glob('*.png'))],'locations.sha256')

def lock():
    check('locations.sha256')
    source=inputs()
    V,status=select(readnum('candidates.csv'),set(map(int,Path('reject.txt').read_text().split())))
    if not V:raise SystemExit('No sites. Abstain.')
    save('decisions.csv',status)
    V.sort(key=lambda r:sha(('blind08|'+r['rank']).encode()))
    V=[dict(id=f'T{i:03d}',**r) for i,r in enumerate(V)]
    save('map.csv',V)
    F=[]
    for s in source:
        subset=[v for v in V if v['scan']==int(s['scan'])]
        if not subset:continue
        im,w=masked(s['file'])
        F.extend(extract(im,v) for v in subset)
    assert len(F)==len(V)
    Path('features.json').write_text(json.dumps(F,allow_nan=False))
    save('distances.csv',distances(F,json.loads((ROOT/'features.json').read_text())))
    P=register(F,json.loads((ROOT/'fit.json').read_text()))
    verify(F,P)
    save('register.csv',P)
    seal(['locations.sha256','reject.txt','decisions.csv','map.csv','features.json','distances.csv','register.csv',ROOT/'frozen.sha256'],'lock.sha256')

def reveal():
    check('lock.sha256')
    check('locations.sha256')
    paths=inputs()
    Path('blind').mkdir()
    for s in paths:
        subset=[v for v in readnum('map.csv') if v['scan']==int(s['scan'])]
        if not subset:continue
        im=Image.open(s['file'])
        for v in subset:card(im,v).save('blind/'+v['id']+'.png')

def evaluate():
    check('lock.sha256')
    check('locations.sha256')
    F=json.loads(Path('features.json').read_text())
    L=labels(F,'A.csv','B.csv')
    save('labels.csv',L)
    score(F,rows('register.csv'),L,rows('distances.csv'))

if __name__=='__main__':
    if not __debug__ or Path.cwd()==ROOT:raise SystemExit('Use a separate workspace and enable assertions.')
    assert sha((ROOT/'frozen.sha256').read_bytes())==sys.argv[2]
    check(ROOT/'frozen.sha256')
    if sys.argv[1] in ('reveal','score'):
        assert sha(Path('lock.sha256').read_bytes())==sys.argv[3]
    {'locate':locate_all,'lock':lock,'reveal':reveal,'score':evaluate}[sys.argv[1]]()

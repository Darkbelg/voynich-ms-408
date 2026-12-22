"""One offline gate for scope, paths, geometry, evidence, selection and source checks."""
import math, hashlib,re
from collections import Counter
from layout import base,team,coord,read,save,parse,panels,groups,sources,Image
from geometry import to_source,to_view
from clipped import xy,uv

def check():
    rows=read(base/'regions.csv')
    scans=read(base/'scans.csv')
    locs=read(base/'selection.csv')
    notes=parse()
    assert len(notes)==len(scans)==len(panels)==32
    assert {int(r['scan']) for r in scans}==set(notes)==set(panels)
    assert len(set(r['id'] for r in rows))==len(rows)
    assert {r['parent_id'] for r in rows}=={r['id'] for r in scans}
    assert set(r['id'] for r in locs)<={r['id'] for r in rows if r['state']=='inspected'}
    assert len(locs)==len(set(r['id'] for r in locs))
    assert {r['panel'] for r in locs if r['rule']=='first'}=={r['panel'] for r in read(coord/'reserve.csv')}
    assert {r['group'] for r in locs}==set(groups.values())
    for name in ('before','supplement'):
        for line in (base/f'{name}.sha256').read_text().splitlines():
            sha,path=line.split()
            assert hashlib.sha256((team/path).read_bytes()).hexdigest()==sha
    checks=Counter()
    coverage=[]
    for scan in scans:
        n=int(scan['scan'])
        assert scan['image_id']==sources[n]['image_id'] and scan['source']=='../../../'+sources[n]['file']
        original=Image.open(team/scan['source'])
        w,h=original.size
        assert (w,h)==(int(scan['width']),int(scan['height']))
        Image.open(team/scan['overlay']).verify()
        refs=[]
        for seq in notes[n]:
            pages=[a['key'] for a in seq if a['kind']=='page']
            assert len(pages)==1 and pages[0] in scan['method']
            refs.extend(pages)
        assert refs[0][:2]!=refs[1][:2]
        bounds=[]
        for t in (base/f'tiles/{n}').glob('*.png'):
            box=tuple(map(int,t.stem.split('_')))
            a,b,c,d=box
            assert 0<=a<c<=w and 0<=b<d<=h
            assert Image.open(t).size==((c-a+1)//2,(d-b+1)//2)
            bounds.append(box)
            coverage.append(dict(scan=n,image_id=scan['image_id'],x0=a,y0=b,x1=c,y1=d,view=str(t.relative_to(team)),reader1=refs[0],reader2=refs[1]))
        xs=sorted({0,w}|{x for b in bounds for x in b[::2]})
        ys=sorted({0,h}|{y for b in bounds for y in b[1::2]})
        for x in xs[:-1]:
            for y in ys[:-1]:
                assert any(a<=x<c and b<=y<d for a,b,c,d in bounds)
        for row in [r for r in rows if int(r['scan'])==n]:
            assert row['image_id']==scan['image_id'] and row['source']==scan['source'] and row['parent_id']==scan['id']
            assert row['basis'] and row['alternative'] and row['panel']
            assert row['state']!='inspected' or row['ccw']!=''
            view=Image.open(team/row['view'])
            W,H=view.size
            assert (W,H)==(int(row['width']),int(row['height']))
            o=int(row['overlap'] or 0)
            for i,j in [(W//2,H//2),(W//3,H//3),(2*W//3,2*H//3),(o,H//2),(W-o-1,H//2)]:
                u,v=i+.5,j+.5
                x,y=to_source(row,u,v)
                assert math.dist((u,v),to_view(row,x,y))<1e-6
                checks['round trips']+=1
                if row['kind']=='ring':
                    # Independently interpolate from the four neighbouring TIFF samples.
                    px,py=math.floor(x-.5),math.floor(y-.5)
                    a,b=x-.5-px,y-.5-py
                    rgb=[sum(original.getpixel((px+k,py+l))[channel]*wx*wy for k,wx in enumerate((1-a,a)) for l,wy in enumerate((1-b,b))) for channel in range(3)]
                    assert max(abs(p-q) for p,q in zip(rgb,view.getpixel((i,j))))<=.501
                    checks['ring samples']+=1
                elif float(row['ccw'] or 0)%90==0:
                    assert original.getpixel((int(x),int(y)))==view.getpixel((i,j))
                    checks['orthogonal samples']+=1
            if o:
                for i in [0,o-1,o,2*o-1]:
                    assert view.getpixel((i,H//2))==view.getpixel((W-2*o+i,H//2))
                checks['seams']+=1
    for r in read(base/'arcs.csv'):
        a={k:int(v) for k,v in r.items() if k not in ('basis','view')}
        assert Image.open(team/r['view']).size==(a['width'],a['height'])
        for u,v in [(0,0),(a['width']/2,a['height']/2),(a['width'],a['height'])]:
            assert math.dist((u,v),uv(a,*xy(a,u,v)))<1e-6
            checks['clipped arc round trips']+=1
    for r in read(base/'repeats.csv'):
        assert r['image_id']==sources[int(r['scan'])]['image_id'] and r['panel'] in [p['panel'] for p in panels[int(r['scan'])]]
    for path in re.findall(r'\]\((\.\./[^)#]+)',(base/'overlap.md').read_text()):
        assert (base/path).is_file(),path
    save('coverage.csv',','.join(coverage[0]),sorted(coverage,key=lambda r:(r['scan'],r['y0'],r['x0'])))
    print('Full-frame tile footprint and two page records per scan',len(scans),'scans',len(coverage),'tiles')
    print('Verified source, orientation and selection references. All source identity checks passed.')
    print('Regions',len(rows),Counter(r['state'] for r in rows))
    print('Geometry',dict(checks))
    print('Selected by stratum, rule, quarantine',Counter((r['stratum'],r['rule'],bool(r['quarantine'])) for r in locs))
if __name__=='__main__':check()

"""Release gate for the offline development package."""
from collections import Counter
import csv,hashlib
import numpy as np
from PIL import Image
from build import output,panels,read,index,Path
from geometry import to_view,to_source

scans=read(output/'scans.csv')
regions=read(output/'regions.csv')
curves=read(output/'rings.csv')
comparison=read(output/'comparison.csv')
ids={r['id']:r for r in regions}
assert len(ids)==len(regions)
assert len(scans)==len(index)==181 and {int(r['scan']) for r in scans}==set(index)
assert sum(len(p) for p in panels.values())==210
assert {r['id'] for r in curves}=={r['id'] for r in regions if r['kind']=='ring'}
tiles=read(output/'coverage.csv')
for r in scans:
    frame=[t for t in tiles if t['scan']==r['scan']]
    top=0
    for y in sorted({int(t['y0']) for t in frame}):
        assert y==top
        edge=0
        span=[t for t in frame if int(t['y0'])==y]
        top=int(span[0]['y1'])
        for t in span:
            assert int(t['x0'])==edge and int(t['y1'])==top
            edge=int(t['x1'])
        assert edge==int(r['width'])
    assert top==int(r['height'])
    n=int(r['scan'])
    assert r['image_id']==index[n]['image_id'] and 'second/' in r['method'] and 'notes/' in r['method']
    assert Path(r['source']).is_file()
    with Image.open(r['overlay']) as im:
        w,h=int(r['width']),int(r['height'])
        assert abs(im.width/w-im.height/h)<.001
        im.load()

for r in regions:
    n=int(r['scan'])
    assert r['image_id']==index[n]['image_id'] and r['panel']
    assert 0<=int(r['x0'])<int(r['x1'])<=int(index[n]['width'])
    assert 0<=int(r['y0'])<int(r['y1'])<=int(index[n]['height'])
    path,line=r['basis'].split()[0].split(':')
    assert Path(path).read_text().splitlines()[int(line)-1].startswith(str(n)+' ')
    if r['state']=='unexamined':continue
    with Image.open(r['view']) as im:
        w,h=im.size
        assert (w,h)==(int(r['width']),int(r['height']))
        im.verify()
    margin=int(r['overlap'] or 0)
    u=margin+(w-2*margin)*np.array([.01,.17,.45,.72,.99])
    v=h*np.array([.17,.43,.50,.66,.82])
    x,y=to_source(r,u,v)
    u1,v1=to_view(r,x,y)
    assert np.allclose([u,v],[u1,v1],rtol=0,atol=1e-6),r['id']

for arc in curves:
    parent=ids[arc['id']]
    if parent['view']==arc['view']:continue
    with Image.open(arc['view']) as im, Image.open(parent['view']) as original:
        m=int(parent['overlap'])
        columns=m+(np.arange(im.width)+int(arc['u_offset'])-m)%int(arc['period'])
        assert np.array_equal(np.asarray(im),np.asarray(original)[:,columns]),arc['id']

for r in read(output/'repeats.csv'):
    assert r['related'] in ids[r['id']]['duplicate'] and r['related'] in ids,r
for r in comparison:
    for k in ('nearest','supplement'):
        if r[k]:assert ids[r[k]]['scan']==r['scan']

# Samples from the actual original, including a non-concentric turn.
with Image.open(ids['s158-022']['source']) as src,Image.open(output/'spiral.png') as strip:
    for row in read(output/'spiral.csv'):
        i=int(row['column'])
        for j in (16,87,150):
            x,y=[int(float(row[k])+(j+.5-88)*float(row['v'+k])) for k in ('x','y')]
            assert src.getpixel((x,y))==strip.getpixel((i,j))
    assert i+1==strip.width
for identifier in ('s157-005','s157-006','s157-011','s114-002','s124-010','s158-023'):
    r=ids[identifier]
    with Image.open(r['source']) as src,Image.open(r['view']) as im:
        for i in np.linspace(1,im.width-2,11).astype(int):
            j=im.height//2
            x,y=to_source(r,i+.5,j+.5)
            if r['kind']=='box':
                if not (int(r['x0'])<=x<int(r['x1']) and int(r['y0'])<=y<int(r['y1'])):
                    assert im.getpixel((i,j))==(255,255,255)
                    continue
                src=src.convert('RGB') if src.mode!='RGB' else src
                if int(r['ccw'])%90==0:assert im.getpixel((i,j))==src.getpixel((int(x),int(y)))
                else:
                    # Check the bilinear footprint around the bicubic point on this tilted line.
                    base=np.asarray(src.crop((int(x)-2,int(y)-2,int(x)+3,int(y)+3)),dtype=float)
                    assert np.abs(base-im.getpixel((i,j))).mean(axis=2).min()<30
            else:
                x-=.5
                y-=.5
                xx,yy=int(x),int(y)
                val=sum(np.array(src.getpixel((xx+a,yy+b)))*(1-abs(x-xx-a))*(1-abs(y-yy-b)) for a in (0,1) for b in (0,1))
                assert np.max(np.abs(val-im.getpixel((i,j))))<=.51
files={Path(r['view']) for r in regions+curves if r['view']}|{Path(r['overlay']) for r in scans}
assert files==set(output.glob('*/*.png'))|set(output.glob('*/*.jpg'))
with open('development.sha256','w') as f:
    files.update(p for p in output.iterdir() if p.is_file())
    files.update(Path('.').glob('*.py'))
    files.update(Path('.').glob('*.csv'))
    for d in ('notes','details','second'):files.update(Path(d).glob('*.*'))
    for path in sorted(files):print(hashlib.sha256(path.read_bytes()).hexdigest(),path,file=f)
print('Verified',len(scans),'scans',len(regions),'regions',len(curves),'curves',
      sum(c['view']!=ids[c['id']]['view'] for c in curves),'partial arc views')
print('States',Counter(r['state'] for r in regions),'unknown',sum(not r['ccw'] for r in regions))
print('Second observations',len(comparison),'supplements',sum(bool(r['supplement']) for r in comparison))
print('Half-turn conflicts',[(r['nearest'],r['supplement']) for r in comparison if r['delta'] and float(r['delta'])>25])
print('No located passage',sorted(set(index)-{int(r['scan']) for r in regions}))

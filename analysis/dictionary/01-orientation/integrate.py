"""Combine the two released orientation maps, leaving both inputs unchanged."""
from pathlib import Path
import csv
import hashlib
import os
import math
import re
from collections import Counter, defaultdict

import numpy as np
from PIL import Image
from geometry import to_source, to_view
from layout_coverage import coverage

os.chdir(Path(__file__).resolve().parent)
dev = Path('development')
team = Path('../05-validation')
reserve = team / 'private'
coord = Path('../coordination')
out = Path('all')
box = ('x0', 'y0', 'x1', 'y1')

def read(path):
    with path.open(newline='', encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))

def write(name, rows):
    with (out / name).open('w', newline='', encoding='utf8') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def frozen(root, manifest):
    hashes = {}
    for line in manifest.read_text().splitlines():
        expected, name = line.split(maxsplit=1)
        path = root / name
        assert digest(path) == expected, path
        hashes[path] = expected
    return hashes

def copy(path, target):
    target.parent.mkdir(exist_ok=True, parents=True)
    target.write_bytes(path.read_bytes())
    return str(target)

def combine(name, field):
    rows = read(dev / name)
    extra = read(reserve / name)
    assert rows[0].keys() == extra[0].keys()
    for r in extra:
        src = team / r[field]
        r[field] = copy(src, out / src.relative_to(reserve))
        # Both teams use the same path depth. Use 01's source convention.
        r['source'] = os.path.relpath(team / r['source'])
    return sorted(rows + extra, key=lambda r:r['id']), extra

def rings(regions):
    rows = read(dev / 'rings.csv')
    # Preserve complete parent strips. Also follow interrupted arcs across north
    # without duplicating more than their 54-pixel context at either end.
    limits = {'s133-012': (278,615), 's134-011': (294,641), 's134-012': (279,629)}
    for r in regions:
        if r['kind'] != 'ring':
            continue
        w, o = int(r['width']), int(r['overlap'])
        period = w - 2*o
        start, end = limits.get(r['id'], (0,360))
        view, offset = r['view'], 0
        if start:
            assert r['ccw'] == '0'
            first = math.floor(period*start/360)
            w = math.ceil(period*end/360)-first+108
            offset = first+o-54
            cols = o+(np.arange(w)+offset-o)%period
            view = str(out/'arcs'/(r['id']+'.png'))
            with Image.open(r['view']) as strip:
                Image.fromarray(np.asarray(strip)[:,cols]).save(view)
        rows.append(dict(id=r['id'],start_deg=start,end_deg=end,view=view,u_offset=offset,
                         width=w,height=r['height'],period=period))
    write('rings.csv', sorted(rows,key=lambda a:a['id']))

def supplementary(regions):
    for name in ('arcs.csv','coverage.csv'):
        rows = read(reserve/name)
        for r in rows:
            src = team/r['view']
            r['view'] = copy(src,out/src.relative_to(reserve))
            if name == 'arcs.csv':
                (r['parent_id'],) = [a['id'] for a in regions if a['scan']==r['scan']
                    and a['basis'].startswith(r['basis']+' ') and all(a[k]==r[k] for k in box)]
        write('arcs.csv' if name=='arcs.csv' else 'reserve-tiles.csv',rows)
    for name in ('spiral.csv','spiral.png','comparison.csv'):
        copy(dev/name,out/name)
    copy(reserve/'overlap.md',out/'overlap.md')
    copy(reserve/'repeats.csv',out/'physical-repeats.csv')
    for note in (reserve/'readers').glob('*.txt'):
        copy(note,out/'readers'/note.name)

def repeat_links():
    rows = read(dev/'repeats.csv')
    # One anchor ID per partial for the existing 02/03 consumers. Work from
    # physical-repeats.csv for context where several main boxes overlap an end.
    for key in ('s168-009','s170-001','s172-007'):
        rows.append(dict(id=key,related='s157-005',scope='part',
            evidence='R1, outer row of 86v3. Same raised pairs, crossed stem, flecks and endpoints. See join-reader.md.'))
    rows.extend([
        dict(id='s169-006',related='s168-006',scope='part',
             evidence='R2, clipped right ends. Lower rows continue in s168-007 and s168-008. Use physical-repeats.csv.'),
        dict(id='s171-001',related='s170-008',scope='part',
             evidence='R3, clipped right ends. Lower rows continue in s170-009. Use physical-repeats.csv.')])
    write('repeats.csv',rows)

def build():
    assert (team/'scored.md').is_file() and (dev.parent/'development-ready.md').is_file()
    frozen(coord, coord/'partition.sha256')
    initial = frozen(Path('.'),Path('development.sha256'))
    held = frozen(team, reserve/'frozen.sha256')
    print('Verified frozen files', len(initial), len(held), flush=True)
    (out/'arcs').mkdir(parents=True,exist_ok=True)
    scans,new_scans = combine('scans.csv','overlay')
    regions,new_regions = combine('regions.csv','view')
    write('scans.csv',scans)
    write('regions.csv',regions)
    rings(new_regions)
    supplementary(new_regions)
    repeat_links()
    base = read(dev/'coverage.csv')
    for r in new_scans + new_regions:
        for k in ('width','height',*box):
            if k in r:
                r[k]=int(r[k])
    write('coverage.csv',sorted(base+list(coverage(new_scans,new_regions)),key=lambda t:int(t['scan'])))
    verify()
    files = [p for p in out.rglob('*') if p.is_file()]
    files += [p for p in initial if p.parent==dev or dev in p.parents]
    files += [Path(name) for name in ('development.sha256','geometry.py','layout_coverage.py','integrate.py','join-reader.md')]
    with open('all.sha256','w') as f:
        for p in sorted(files):
            print(digest(p),p,sep='  ',file=f)

def verify():
    sources = {r['order']:r for r in read(Path('../../../index.csv'))}
    split = {r['scan']:r['split'] for r in read(coord/'split.csv')}
    areas=defaultdict(list)
    for name in ('development','reserve'):
        for r in read(coord/(name+'.csv')):
            assert split[r['scan']]==name
            areas[r['scan']].append(r['panel'])
    assert set(areas)==set(sources)==set(split) and sum(map(len,areas.values()))==244
    scans=read(out/'scans.csv')
    frames={s['scan']:s for s in scans}
    assert len(frames)==len(scans)==len(sources)==213
    for s in scans:
        n=s['scan']
        src=sources[n]
        assert s['id']==f's{int(n):03}' and s['panel'].split('|')==areas[n]
        assert all(s[k]==src[k] for k in ('width','height','image_id'))
        assert s['source']=='../../../'+src['file'] and digest(Path(s['source']))==src['sha256']
        with Image.open(s['overlay']) as im:
            assert abs(im.width/int(s['width'])-im.height/int(s['height']))<.001
            im.verify()
    records=read(out/'regions.csv')
    ids={r['id']:r for r in records}
    assert len(ids)==len(records)==2400
    assert [r for r in records if split[r['scan']]=='development']==read(dev/'regions.csv')
    for r in records:
        n=r['scan']
        s=frames[n]
        assert r['parent_id']==s['id'] and r['source']==s['source'] and r['image_id']==s['image_id']
        assert set(r['panel'].split('|'))<=set(areas[n])
        x,y,a,b=[int(r[k]) for k in box]
        assert 0<=x<a<=int(s['width']) and 0<=y<b<=int(s['height'])
        if split[n]=='reserve':
            for reader,line in re.findall(r'\b([a-e][12]):(\d+)\b',r['basis']+' '+r['alternative']):
                raw=(out/'readers'/(reader+'.txt')).read_text().splitlines()[int(line)-1]
                assert raw.split()[0]==n
        with Image.open(r['view']) as im:
            assert im.size==(int(r['width']),int(r['height']))
            o=int(r['overlap'] or 0)
            for u,v in ((o+.5,.5),(im.width*.43,im.height*.7),(im.width-o-.5,im.height-.5)):
                assert math.dist((u,v),to_view(r,*to_source(r,u,v)))<1e-6
            im.verify()
    curves=read(out/'rings.csv')
    assert len(curves)==len({r['id'] for r in curves})==168
    assert {r['id'] for r in curves}=={r['id'] for r in records if r['kind']=='ring'}
    for arc in curves:
        r=ids[arc['id']]
        o=int(r['overlap'])
        assert int(arc['period'])==int(r['width'])-2*o
        with Image.open(arc['view']) as im:
            assert im.size==(int(arc['width']),int(arc['height']))
            if arc['view']!=r['view']:
                cols=o+(np.arange(im.width)+int(arc['u_offset'])-o)%int(arc['period'])
                with Image.open(r['view']) as src:
                    assert np.array_equal(np.asarray(im),np.asarray(src)[:,cols])
    for arc in read(out/'arcs.csv'):
        r=ids[arc['parent_id']]
        assert r['state']=='unresolved' and all(r[k]==arc[k] for k in ('scan','image_id',*box))
        w,h=int(arc['width']),int(arc['height'])
        q=np.deg2rad(int(arc['start'])+(np.arange(w)+.5)*(int(arc['end'])-int(arc['start']))/w)
        d=int(arc['outer'])-np.arange(h)[:,None]-.5
        i=np.floor(int(arc['cx'])+d*np.sin(q)).astype(int)
        j=np.floor(int(arc['cy'])-d*np.cos(q)).astype(int)
        x,y,a,b=[int(arc[k]) for k in box]
        valid=(i>=x)&(i<a)&(j>=y)&(j<b)
        with Image.open(arc['view']) as im, Image.open(r['source']) as src:
            pix=np.asarray(im)
            assert valid.any() and (pix[~valid]==255).all()
            assert np.array_equal(pix[valid],np.asarray(src)[j[valid],i[valid]])
    tiles=read(out/'coverage.csv')
    for n,s in frames.items():
        group=[t for t in tiles if t['scan']==n]
        top=0
        for y in sorted({int(t['y0']) for t in group}):
            assert y==top
            line=[t for t in group if int(t['y0'])==y]
            top=int(line[0]['y1'])
            edge=0
            for t in line:
                assert t['image_id']==s['image_id'] and int(t['x0'])==edge and int(t['y1'])==top>y
                assert int(t['x1'])>edge and set(t['basis'].split('|'))<=set(ids)|{s['id']}
                edge=int(t['x1'])
            assert edge==int(s['width'])
        assert top==int(s['height'])
    for r in read(out/'repeats.csv'):
        assert r['id'] in ids and r['related'] in ids
    for r in read(out/'reserve-tiles.csv'):
        assert Path(r['view']).is_file() and r['reader1']!=r['reader2']
        assert all(r[k] in frames[r['scan']]['method'] for k in ('reader1','reader2'))
    print('Frames',len(frames),'panels',sum(map(len,areas.values())),'coverage',len(tiles))
    print('Regions',len(ids),Counter(r['state'] for r in records),'no turn',sum(not r['ccw'] for r in records))
    print('Rings',len(curves),'arc crops',sum(r['view']!=ids[r['id']]['view'] for r in curves))
    print('Repeat links',len(read(out/'repeats.csv')),'clipped alternatives',len(read(out/'arcs.csv')))

if __name__=='__main__':
    build()

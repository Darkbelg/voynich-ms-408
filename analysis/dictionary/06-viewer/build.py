"""Build the file-only viewer from neutral metadata and released development layout."""
import csv
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
COORD = HERE.parent / "coordination"


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def catalogue():
    for line in (COORD / "partition.sha256").read_text().splitlines():
        digest, name = line.split()
        if hashlib.sha256((COORD / name).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Changed partition input {name}")
    split = rows(COORD / "split.csv")
    assignments = {int(r["scan"]): r for r in split}
    scans = {}
    images = set()
    for r in rows(HERE.parents[2] / "index.csv"):
        n = int(r["order"])
        if n in scans or r["image_id"] in images:
            raise ValueError(f"Repeated scan or image at {n}")
        images.add(r["image_id"])
        scans[n] = dict(scan=n, image_id=r["image_id"], label=r["yale_label"],
                        width=int(r["width"]), height=int(r["height"]),
                        group=assignments[n]["group"], split=assignments[n]["split"],
                        panels=[], coverage=[])
    if len(split) != 213 or set(scans) != set(range(1, 214)) or scans.keys() != assignments.keys():
        raise ValueError("Check scan IDs and assignments")
    for kind, count, areas in (("development", 181, 210), ("reserve", 32, 34)):
        panels = rows(COORD / (kind + ".csv"))
        members = {n for n, s in scans.items() if s["split"] == kind}
        if len(panels) != areas or len(members) != count or members != {int(p["scan"]) for p in panels}:
            raise ValueError(f"Check neutral {kind} panels")
        for p in panels:
            scan = scans[int(p["scan"])]
            box = [int(p[k]) for k in ("left", "top", "right", "bottom")]
            l, t, r, b = box
            if not (0 <= l < r <= scan["width"] and 0 <= t < b <= scan["height"]):
                raise ValueError(f"Panel outside scan {scan['scan']}")
            scan["panels"].append(dict(panel=p["panel"], box=box))
    return dict(stage="Metadata only", scans=[scans[n] for n in sorted(scans)],
                occurrences=[], comparisons=[])


ORIENT = HERE.parent / '01-orientation'
ROOT = HERE.parents[2]


def box(row, scan):
    coords = [int(row[k]) for k in ('x0','y0','x1','y1')]
    l,t,r,b = coords
    if not (0 <= l < r <= scan['width'] and 0 <= t < b <= scan['height']):
        raise ValueError(f"Outside scan {scan['scan']} {coords}")
    return coords


def check_partition(scan):
    pixels = 0
    for i, patch in enumerate(scan['coverage']):
        l,t,r,b = patch['box']
        pixels += (r-l)*(b-t)
        for previous in scan['coverage'][:i]:
            x,y,u,v = previous['box']
            if min(r,u)>max(l,x) and min(b,v)>max(t,y):
                raise ValueError(f"Coverage overlap on {scan['scan']}")
    if pixels != scan['width']*scan['height']:
        raise ValueError(f"Layout gaps on {scan['scan']}")


def layout(data, combined=False):
    release = 'all' if combined else 'development'
    if combined and not (ORIENT/'all-ready.md').is_file():
        raise ValueError('Combined orientation not released')
    if not (ORIENT / 'development-ready.md').is_file():
        raise ValueError('Development not released')
    scans = {s['scan']:s for s in data['scans'] if combined or s['split']=='development'}
    index = {int(r['order']):r for r in rows(ROOT / 'index.csv')}
    copies = {r['scan']:r for r in json.loads((HERE/'frames.json').read_text())}
    if combined:
        copies.update({r['scan']:r for r in json.loads((HERE/'reserve-frames.json').read_text())})
    hashes = {k:v for v,k in (line.split(maxsplit=1) for line in
                               (ORIENT/(release+'.sha256')).read_text().splitlines())}

    def file(name):
        if not name.startswith(('development/',release+'/')) or '..' in Path(name).parts:
            raise ValueError(f"Unexpected release path {name}")
        path = ORIENT/name
        if hashlib.sha256(path.read_bytes()).hexdigest() != hashes[name]:
            raise ValueError(f"Release checksum mismatch {name}")
        return '../01-orientation/'+name

    def table(name):
        return rows(HERE / file(release+'/'+name+'.csv'))

    def lookup(r):
        n = int(r['scan'])
        s = scans[n]
        if s['image_id'] != r['image_id'] or ('source' in r and
                (ORIENT/r['source']).resolve() != (ROOT/index[n]['file']).resolve()):
            raise ValueError(f"Wrong source on {n}")
        return s

    frames = table('scans')
    if len(frames)!=len(scans) or {int(r['scan']) for r in frames}!=scans.keys() or copies.keys()!=scans.keys():
        raise ValueError("Check release frames")
    for r in frames:
        s = lookup(r)
        n = s['scan']
        copy = copies[n]
        if (copy['image_id']!=s['image_id'] or copy['sha256']!=index[n]['sha256']
                or copy['preview']!='frames/'+s['image_id']+'.png'
                or not (HERE/copy['preview']).is_file()
                or (s['width'],s['height'])!=(int(r['width']),int(r['height']))):
            raise ValueError(f"Check frame {n}")
        s.update(copy, original='../../../'+index[n]['file'], overlay=file(r['overlay']),
                 method=r['method'], duplicate=r['duplicate'], id=r['id'])
    for r in table('coverage'):
        s = lookup(r)
        if r['level']!='layout only' or r['state'] not in ('inspected','unresolved','obscured','blank','unexamined'):
            raise ValueError(r)
        s['coverage'].append(dict(box=box(r,s),state=r['state'],basis=r['basis']))
    for s in scans.values():
        check_partition(s)

    rings = {r['id']:r for r in table('rings')}
    regions = {}
    for r in table('regions'):
        s = lookup(r)
        key = r['id']
        if key in regions or r['parent_id'] != s['id']:
            raise ValueError(key)
        coords = box(r,s)
        l,t,right,bottom = coords
        margin = max(120,round(max(right-l,bottom-t)*.12))
        context = [max(0,l-margin),max(0,t-margin),min(s['width'],right+margin),min(s['height'],bottom+margin)]
        ccw = int(r['ccw']) if r['ccw'] else None
        stored = dict(kind=r['kind'],box=coords,ccw=ccw,width=int(r['width']),height=int(r['height']),
                      path=file(r['view']))
        if r['kind']=='ring':
            arc = rings.pop(key)
            stored.update({k:int(r[k]) for k in ('cx','cy','radius','overlap','halfheight')})
            if int(arc['period'])!=stored['width']-2*stored['overlap'] or int(arc['height'])!=stored['height']:
                raise ValueError(f"Strip geometry mismatch {key}")
            if arc['view']!=r['view']:
                stored['arc'] = dict(path=file(arc['view']), **{k:int(arc[k]) for k in
                    ('start_deg','end_deg','period','width','height','u_offset')})
        regions[key] = dict(id=key,scan=s['scan'],image_id=s['image_id'],panel=r['panel'],parent_id=s['id'],
            box=coords,context=context,angles=[] if ccw is None else [ccw],stored=stored,
            basis=r['basis'],scale='Layout '+r['kind'],state=r['state'],notes=r['alternative'],
            uncertainty=[] if r['state']=='inspected' else [r['state'].capitalize()+' layout'],
            duplicate=r['duplicate'],group=s['group'],support=[],parents=[],alternatives=[],
            observations=[],repeats=[])
    if rings:
        raise ValueError('Unlinked ring table entries')
    for r in table('comparison'):
        ids = [r[k] for k in ('nearest','supplement') if r[k]]
        for key in ids:
            if regions[key]['scan']!=int(r['scan']):
                raise ValueError(key)
            regions[key]['observations'].append(r)
    for r in table('repeats'):
        for a,b in (('id','related'),('related','id')):
            regions[r[a]]['repeats'].append(dict(id=r[b],scope=r['scope'],evidence=r['evidence']))
    if combined:
        for r in table('reserve-tiles'):
            s = lookup(r)
            s.setdefault('footprints',[]).append(dict(box=box(r,s),path=file(r['view']),readers=[r['reader1'],r['reader2']]))
        for r in table('arcs'):
            obj = regions[r['parent_id']]
            if obj['box']!=box(r,lookup(r)) or obj['scan']!=int(r['scan']):
                raise ValueError(r['parent_id'])
            obj['companion'] = dict(path=file(r['view']),box=obj['box'],basis=r['basis'],
                **{k:int(r[k]) for k in ('cx','cy','start','end','outer','width','height')})
        data['physical'] = table('physical-repeats')
    spiral = table('spiral')
    if [int(r['column']) for r in spiral]!=list(range(len(spiral))):
        raise ValueError('Nonsequential spiral map')
    data['spiral'] = dict(path=file(release+'/spiral.png'),width=len(spiral),height=176,
        columns=[[float(r[k]) for k in ('x','y','vx','vy')] for r in spiral])
    for key in ('s158-022','s158-023'):
        regions[key]['spiral'] = True
    data['occurrences'].extend(regions.values())
    data['stage'] = 'All scans · layout survey' if combined else 'Development · layout survey'
    return data


def add_controls(data,chunks):
    sites = {o['id']:o for o in data['occurrences'] if 'site' in o and o['scan'] in chunks}
    for key, o in sites.items():
        for other in o['site']['comparison']['negative_ids']:
            target = sites[other]
            if target['site']['comparison']['states'] != ['absent','absent']:
                raise ValueError(f'Unconfirmed control {other}')
            data['comparisons'].append(dict(query_id=key, id=other, query_angle=o['site']['ccw'],
                angle=target['site']['ccw'], status='Directed control · absence of the specified detail',
                detail='Question at '+key+' compared with recorded absence at '+other+'. Selected locally.'))


def write_chunks(data,chunks):
    (HERE/'details').mkdir(exist_ok=True)
    for scan in data['scans']:
        if scan['scan'] not in chunks:
            continue
        chunk = chunks.pop(scan['scan'])
        scan['details'] = 'details/'+scan['image_id']+'.js'
        payload = json.dumps(chunk, ensure_ascii=False, separators=(',',':'))
        (HERE/scan['details']).write_text('document.currentScript.payload = '+payload+';\n',encoding='utf-8')


def details(data):
    from components import components
    from boundaries import boundaries

    chunks = {s['scan']:dict(scan=s['scan']) for s in data['scans'] if s['split']=='development'}
    boundaries(data,chunks)
    components(data,chunks)
    add_controls(data,chunks)
    from catalogue import catalogue04
    from retrieval import exchange, grids
    catalogue04(data,chunks)
    exchange(data,chunks)
    grids(data,chunks)
    write_chunks(data,chunks)
    data['stage'] = 'Development · locked comparisons'
    return data


if __name__ == "__main__":
    data = json.dumps(details(layout(catalogue())), ensure_ascii=False, separators=(",", ":"))
    (HERE / "development-records.js").write_text("window.dictionary = " + data + ";\n", encoding="utf-8")

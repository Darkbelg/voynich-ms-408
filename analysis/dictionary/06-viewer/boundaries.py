"""Join the released 03 observation geometry to the development views."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOUNDARY = HERE.parent / '03-boundaries'


def boundaries(data, chunks, extension=False):
    release = "all" if extension else "development"
    hashes = {k:v for v,k in (line.split(maxsplit=1) for line in
                               (BOUNDARY/(release+'.sha256')).read_text().splitlines())}

    def checked(name):
        path = BOUNDARY/name
        if hashlib.sha256(path.read_bytes()).hexdigest() != hashes[name]:
            raise ValueError(f'03 hash mismatch {name}')
        return path

    checked(release+'-ready.md')
    scans = {s['scan']:s for s in data['scans'] if s['scan'] in chunks}
    regions = {r['id']:r for r in data['occurrences'] if 'stored' in r and r['scan'] in scans}

    def observations(name):
        with checked(release+'/'+name+'.jsonl').open('rb') as stream:
            if extension:
                # The earlier prefix was already imported into the development snapshot.
                with (BOUNDARY/'development'/(name+'.jsonl')).open('rb') as frozen:
                    for part in iter(lambda: frozen.read(1024*1024),b''):
                        if stream.read(len(part))!=part:
                            raise ValueError('Changed development prefix in '+name)
            for line in stream:
                row = json.loads(line)
                scan = scans[row['scan']]
                if row['image_id'] != scan['image_id']:
                    raise ValueError(row)
                for key in row.get('parent_ids', []):
                    if regions[key]['scan'] != scan['scan']:
                        raise ValueError(key)
                if 'source' in row and (BOUNDARY/row['source']).resolve()!=(HERE/scan['original']).resolve():
                    raise ValueError(row['source'])
                yield row

    for r in observations('coverage'):
        key = r['parent_id']
        s = scans[r['scan']]
        if key == s['id'] and r['state']=='unexamined':
            s['boundaryDefault'] = r['reason']
        else:
            parent = regions[key]
            if r['scan']!=parent['scan'] or r['box']!=parent['box'] or (
                    r['state'] != ('obscured' if parent['state']=='obscured' else 'unresolved')
                    or r.get('layout_state',parent['state'])!=parent['state']):
                raise ValueError(key)
            parent['boundary'] = r

    for r in observations('exceptions'):
        regions[r['parent_ids'][0]]['review'] = r
    for r in observations('close'):
        r['readerPath'] = '../03-boundaries/'+checked(r['evidence'][0]).relative_to(BOUNDARY).as_posix()
        for key in r['parent_ids']:
            regions[key].setdefault('intervals',[]).append(r)

    seen, lines = set(), set()
    for r in observations('relations'):
        key = r['parent_ids'][0]
        parent = regions[key]
        stored = parent['stored']
        if r['kind']=='spiral':
            view, trim, offset = data['spiral'], 0, 0
            if not all(regions[k].get('spiral') for k in r['parent_ids']):
                raise ValueError(key)
        else:
            if key in seen or parent['boundary']['record']!=r['id'] or parent['box']!=r['box']:
                raise ValueError(key)
            if (not r['lines']) != ('review' in parent):
                raise ValueError('Check failed guide review '+key)
            if extension:
                if r['state']!=parent['state'] or r['repeat_of']!=parent['trace']['repeat_of']:
                    raise ValueError('State mismatch '+key)
                if r.get('clipped_alternative') and (BOUNDARY/r['clipped_alternative']['view']).resolve()!=(HERE/parent['companion']['path']).resolve():
                    raise ValueError('Clipped alternative mismatch '+key)
                for rid,box in r.get('obscured_sites',{}).items():
                    if regions[rid]['state']!='obscured' or regions[rid]['box']!=box:
                        raise ValueError('Obscuration mismatch '+key)
            seen.add(key)
            view = stored.get('arc',stored)
            trim = 54 if 'arc' in stored else stored.get('overlap',0)
            offset = view.get('u_offset',0)
        if (BOUNDARY/r['view']).resolve() != (HERE/view['path']).resolve() or (r['u_trim'],r['u_parent']) != (trim,offset):
            raise ValueError(f"Unaligned 03 view {key}")
        for guide in r['lines']:
            size = len(guide['body'])
            if (guide['id'] in lines or len(guide['between']) != size-1+int(guide['closed'])
                    or guide['closed'] != (r['kind']=='ring' and 'arc' not in stored)):
                raise ValueError(guide['id'])
            lines.add(guide['id'])
        chunks[r['scan']].setdefault('boundaries',{})[r['id']] = r
    if seen!=regions.keys() or not all('boundaryDefault' in s for s in scans.values()):
        raise ValueError('Incomplete 03 release')

"""Frozen directed relationships and optional local browsing grids for the selected release."""
import base64
import json
import mmap
from collections import Counter
from pathlib import Path
from catalogue import checked04

HERE = Path(__file__).resolve().parent
RELEASE = HERE.parent / '04-families'


def rows(name,combined):
    with checked04(name+'.jsonl',combined).open() as stream:
        yield from map(json.loads,stream)


def exchange(data,chunks,combined=False):
    base = RELEASE/('all' if combined else 'development')
    scans = {s['scan']:s for s in data['scans'] if combined or s['split']=='development'}
    sites = {o['id']:o for o in data['occurrences'] if 'site' in o}
    compact = {}
    merged = set()
    for r in rows('occurrences',combined):
        key = r['id']
        s = scans[r['scan']]
        row = chunks[r['scan']]['index'][key]
        if (key in compact or r['image_id']!=s['image_id'] or r['group']!=s['group']
                or (base/r['source']).resolve()!=(HERE/s['original']).resolve()
                or r['parents']!=[row['parent']] or any(r[k]!=row[k] for k in ('scale','rect','box'))):
            raise ValueError(f'04 pointer mismatch {key}')
        if key in sites:
            site = sites[key]
            if any(site[k]!=r[k] for k in ('box','context','scan','image_id','panel')):
                raise ValueError(f'04 field mismatch {key}')
            site['retrieval'] = r
            merged.add(key)
        compact[key] = r
    if merged!=sites.keys() or len(compact)!=(1445 if combined else 1229):
        raise ValueError('04 compact records incomplete')
    reviews = {(r['query'],r['turn'],r['scan']):r for r in rows('reviews',combined)}
    queries = {}
    counts = Counter()
    for q in rows('matches',combined):
        key = q['query_id']
        source = compact[key]
        groups = {source['group']}
        if (key,q['turn']) in queries or (q['status']=='withheld' and q['hits']):
            raise ValueError(key)
        queries[key,q['turn']] = q
        counts[q['status']] += 1
        for rank,hit in enumerate(q['hits'],1):
            target = compact[hit['id']]
            row = chunks[target['scan']]['index'][hit['id']]
            if target['group'] in groups or rank!=hit['rank'] or row['block']:
                raise ValueError(hit['id'])
            groups.add(target['group'])
            counts['hits'] += 1
            if 'notes' in hit:
                check = reviews.pop((key,q['turn'],target['scan']))
                if check['state']!=hit['status'] or check['detail']!=hit['detail']:
                    raise ValueError(hit['id'])
                for path in hit['notes']:
                    if not (base/path).is_file():
                        raise ValueError(path)
            elif hit['status']!='unreviewed':
                raise ValueError(hit['id'])
    if combined:
        previous = data['queries']
        values = list(queries.values())
        if (len(previous)!=281 or values[:281]!=previous or
                any(q.get('phase')!='post-scoring' for q in values[281:])):
            raise ValueError('Historical panel or new phase mismatch')
    expected = dict(ranked=254,withheld=83,hits=1270) if combined else dict(ranked=211,withheld=70,hits=1055)
    if reviews or counts!=expected:
        raise ValueError(f'04 exchange totals {counts}')
    data['panels'] = [r for key,r in compact.items() if key not in sites]
    data['queries'] = list(queries.values())


def grids(data,chunks,combined=False):
    # A stable ID travels with every grid. Store only admissible targets.
    (HERE/'grids').mkdir(exist_ok=True)
    with checked04('grid.u8',combined).open('rb') as stream, mmap.mmap(stream.fileno(),0,access=mmap.ACCESS_READ) as grids:
        for s in data['scans']:
            if s['scan'] not in chunks:
                continue
            entries, raw = [], bytearray()
            for key,r in chunks[s['scan']]['index'].items():
                if r['block']:
                    continue
                pos = 256*r['offset']
                raw.extend(grids[pos:pos+256])
                entries.append([key,r['rect'],r['box'],r['ccw']])
            if len(entries)!=s['retrieval']['losses']['ranked_pool'] or len(raw)!=len(entries)*256:
                raise ValueError(s['scan'])
            if not entries:
                continue
            s['grid'] = 'grids/'+s['image_id']+'.js'
            payload = dict(scan=s['scan'],entries=entries,bytes=base64.b64encode(raw).decode('ascii'))
            (HERE/s['grid']).write_text('document.currentScript.payload = '+json.dumps(payload,separators=(',',':'))+';\n')

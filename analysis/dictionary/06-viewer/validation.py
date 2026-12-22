"""Rebase the released 05 evidence without changing the frozen development build."""
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
from build import HERE, ROOT, catalogue, rows, box, layout

VALID = HERE.parent/'05-validation'
def verify_release():
    for name in ['scored.sha256','private/frozen.sha256','private/masked.sha256',
                 'private/votes.sha256','private/returns.sha256','private/input.sha256']:
        for line in (VALID/name).read_text().splitlines():
            digest, rel = line.split(maxsplit=1)
            if hashlib.sha256((VALID/rel).read_bytes()).hexdigest()!=digest:
                raise ValueError(f'05 verification failed for {rel}')


def table(name):
    return rows(VALID/'private'/(name+'.csv'))


def path05(name):
    path = VALID/name
    if not path.is_file():
        raise ValueError(name)
    return '../05-validation/'+name


def cases(scans,regions):
    selection = {r['id']:r for r in table('selection')}
    repeat = {(r['repeat'],r['scan']):r for r in table('repeats')}
    predictions = {r['query_id']:r for r in map(json.loads,(VALID/'private/predictions04.jsonl').read_text().splitlines())}
    unsupported = table('unsupported')
    if (len(selection)!=64 or predictions.keys()!=selection.keys() or len(unsupported)!=320 or
        {(u['query'],u['scale']) for u in unsupported if u['status']=='abstain'} !=
            {(key,scale) for key in selection for scale in ('cell','site','1','2','3')}):
        raise ValueError('Check unsupported query scales')
    index = {int(r['order']):r for r in rows(ROOT/'index.csv')}
    votes = {}
    for path in (VALID/'private/judgments').glob('*.tsv'):
        with path.open() as stream:
            for code,vote,reason in csv.reader(stream,delimiter='\t'):
                votes[code,path.stem] = vote,reason
    by_query = {}
    for r in table('scores'):
        key = r['query']
        code = r['code']
        for k in ('box','core','rect','query_rect'):
            r[k] = json.loads(r[k]) if r[k] else None
        for k in ('scan','target_scan','extra_turn'):
            r[k] = int(r[k])
        if r['image_id']!=scans[r['scan']]['image_id'] or r['target_image']!=index[r['target_scan']]['image_id']:
            raise ValueError(code)
        for i in ('1','2'):
            if votes.pop((code,r['judge'+i]))!=(r['vote'+i],r['reason'+i]):
                raise ValueError(code)
        for suffix in ('.jpg','A.png','B.png'):
            path05('private/cards/'+code+suffix)
        if r['role']=='repeat':
            for n,coords in ((r['scan'],r['box']),(r['target_scan'],r['core'])):
                if box(repeat[r['target'],str(n)],scans[n])!=coords:
                    raise ValueError(code)
        else:
            q = predictions[key]
            if regions[key]['box']!=r['box'] or q['query']['box']!=r['query_rect'] or len(q['hits'])!=5:
                raise ValueError(key)
            if r['role'] in ('first','second','third'):
                hit = q['hits'][('first','second','third').index(r['role'])]
                if (hit['id'],hit['box'],hit['rect'],hit['score'])!=(r['target'],r['core'],r['rect'],float(r['score'])):
                    raise ValueError(code)
            elif r['role']=='half' and (r['target']!=q['hits'][0]['id'] or r['extra_turn']!=180):
                raise ValueError(code)
            r['quarantine'] = selection[key]['quarantine']
            path05(r['target_view'])
        by_query.setdefault(key,[]).append(r)
    if votes or len(by_query)!=68 or sum(map(len,by_query.values()))!=324:
        raise ValueError('Incomplete judgment ledger')
    for key,q in predictions.items():
        first = by_query[key][0]
        if first['role']!='first':
            raise ValueError(key)
        for rank,hit in enumerate(q['hits'][3:],4):
            item = {k:first[k] for k in ('query','scan','panel','box','query_rect','ccw','rule','group','stratum','quarantine')}
            item.update(role=str(rank),code=key+'-'+str(rank),result='unreviewed',target=hit['id'],
                parent=hit['parent'],target_scan=hit['scan'],target_panel=index[hit['scan']]['yale_label'],
                target_scale=hit['scale'],core=hit['box'],rect=hit['rect'],score=str(hit['score']),
                target_ccw=hit['angle'],extra_turn=0)
            by_query[key].append(item)
    return by_query


def combine_layout():
    # Keep the locked comparisons and development details in their original coordinate systems.
    data = json.loads((HERE/'development-records.js').read_text().split(' = ',1)[1].rstrip(';\n'))
    combined = layout(catalogue(),combined=True)
    if len(data['scans'])!=len(combined['scans']): raise ValueError('Scan count')
    for s,latest in zip(data['scans'],combined['scans']):
        if s['image_id']!=latest['image_id']:
            raise ValueError(s['scan'])
        s.update(latest)
    existing = {o['id']:o for o in data['occurrences']}
    for o in combined['occurrences']:
        if o['id'] in existing:
            prior = existing[o['id']]
            if prior['stored']!=o['stored'] or prior['box']!=o['box']:
                raise ValueError(o['id'])
            prior.update(o)
        else:
            data['occurrences'].append(o)
    data['spiral'] = combined['spiral']
    data['physical'] = combined['physical']
    data['stage'] = 'All layouts · development index'
    return data


def write_validation(data):
    verify_release()
    scans = {s['scan']:s for s in data['scans']}
    regions = {o['id']:o for o in data['occurrences'] if 'stored' in o}
    if table('repeats')!=data['physical'] or len(regions)!=2400:
        raise ValueError('Incomplete orientation join')
    results = cases(scans,regions)
    payload = dict(cases=results,repeats=data['physical'])
    (HERE/'validation-data.js').write_text('window.validation = '+json.dumps(payload,ensure_ascii=False,separators=(',',':'))+';\n')
    print(len(regions),'regions. Comparison rows by result',Counter(r['result'] for group in results.values() for r in group))


if __name__=='__main__':
    data = combine_layout()
    write_validation(data)
    (HERE/'records.js').write_text('window.dictionary = '+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n')

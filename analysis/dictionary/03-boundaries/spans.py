"""Read the released 03 profiles without deciding on a single division."""
from pathlib import Path
import json

BASE=Path(__file__).resolve().parent


def observations(path=BASE/'development/relations.jsonl'):
    with Path(path).open() as fh:
        for line in fh:
            yield json.loads(line)


def spans(record, size=1, include_alternates=False):
    """Yield groups of exactly size consecutive primary runs, with source boxes."""
    if size<1:
        raise ValueError('positive size required')
    special=record['duplicate'] or record['repeat_of'] or record['kind']=='spiral'
    if special and not include_alternates:
        return
    for line in record['lines']:
        body=line['body']
        n=len(body)
        if size>n: continue
        for start in range(n if line['closed'] and size<n else n-size+1):
            ids=[(start+i)%n for i in range(size)]
            parts=[body[i] for i in ids]
            overlaps=sorted({other for p in parts for other in p['overlaps']})
            if overlaps and not include_alternates: continue
            flags={f for p in parts for f in p['flags']}
            if special: flags.add('alternate-exposure-or-fit')
            if overlaps: flags.add('overlap')
            if record['state']!='inspected': flags.add('orientation-uncertain')
            if record['interruption']: flags.add('inspect-context')
            if any(str(c) in record['cross'] for p in parts for c in p['components']):
                flags.add('multiple-guides')
            gaps=[line['between'][i] for i in ids[:-1]]
            if any(g['shared'] for g in gaps): flags.add('mask-connected')
            if any(g['gap']>45 for g in gaps): flags.add('long-interval')
            if any(g['cover'][0] or g['cover'][1] for g in gaps): flags.add('off-band')
            # This leaf is a verified instance of a drawing crossing both runs.
            if record['id']=='b-s020-006' and any(2403 in p['components'] for p in parts):
                flags.add('illustration')
                if not include_alternates: continue
            x,y,X,Y=zip(*(p['box'] for p in parts))
            yield dict(id=line['id']+'@'+str(parts[0]['u'][0])+'+'+str(size),
                       scan=record['scan'],image_id=record['image_id'],panel=record['panel'],
                       source=record['source'],box=[min(x),min(y),max(X),max(Y)],
                       parents=[line['id']]+record['parent_ids'],ccw=record['ccw'],
                       u=[p['u'] for p in parts],gaps=gaps,flags=sorted(flags),overlaps=overlaps)


if __name__=='__main__':
    import sys
    region,size=sys.argv[1:3]
    for r in observations():
        if region in r['parent_ids']:
            for item in spans(r,int(size),True):
                print(json.dumps(item,separators=(',',':')))

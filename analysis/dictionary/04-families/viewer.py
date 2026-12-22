"""Small viewer exchange for the directed comparison panel."""
from collections import Counter, defaultdict
from build_index import A,B,C,HERE,table,rows
from joins import D,emit

sources={s['scan']:s for s in rows(B/'sources.jsonl')}
regions={s['id']:s for s in table(A/'regions.csv')}
groups={int(s['scan']):s['group'] for s in table(HERE.parent/'coordination/split.csv')}
paired={s['id']:s for s in rows(D/'evidence.jsonl') if 'observations' in s}
sites={s['id']:s for s in rows(B/'sites.jsonl')}
review={(s['query'],s['turn'],s['scan']):s for s in rows(D/'reviews.jsonl')}
data=list(rows(D/'ranked.jsonl'))
occurrences={}
rivals=defaultdict(set)
edges=[]
for r in data:
    q=r['query']
    if 'source' in q:
        continue
    key=q['id']
    occurrences[key]=q
    if key.startswith('b-'):
        rivals[key.split('+')[0]].add(key)
    blocked=False
    if key in paired:
        choice=paired[key]['comparison']
        blocked=('unobservable' in choice['states'] or 'unclear' in choice['states']
                 or q['angle'] is None or sites[key].get('duplicate')
                 or regions.get(q['parent'],{}).get('state')!='inspected')
    edge=dict(query_id=key,query_angle=r['query_angle'],turn=r['turn'],status='withheld' if blocked else r['status'],
              exclusions=r['exclusions'],hits=[])
    if not blocked:
        for i,h in enumerate(r['hits']):
            occurrences[h['id']]=h
            check=review.pop((key,r['turn'],h['scan']),None)
            hit={k:h[k] for k in ['id','angle','score','cosine','query_excess','hit_excess']}
            hit.update(rank=i+1,status=check['state'] if check else 'unreviewed',
                       detail=check['detail'] if check else 'Geometric neighbour only')
            if check:
                hit['notes']=[f'../reader-{c}/notes.md' for c in check['readers']]
            edge['hits'].append(hit)
    edges.append(edge)
assert not review
with (D/'matches.jsonl').open('x') as out:
    for edge in edges:
        emit(out,edge)
gaps={}
requested={key.split('@')[0] for key in occurrences if key.startswith('b-')}
for r in rows(C/'relations.jsonl'):
    for g in r['lines']:
        if g['id'] not in requested:
            continue
        for i,b in enumerate(g['body']):
            base=g['id']+'@'+str(b['u'][0])
            for size in (1,2,3):
                key=base+'+'+str(size)
                if key in occurrences:
                    gaps[key]=[g['between'][(i+j)%len(g['body'])] for j in range(size-1)]
with (D/'occurrences.jsonl').open('x') as out:
    for key,h in sorted(occurrences.items()):
        src=sources[h['scan']]
        p=regions.get(h['parent'],{})
        x,y,X,Y=h['box']
        site=sites.get(key,{})
        notes=h['flags']+([h['block']] if h['block'] else [])
        if key in paired:
            notes+=paired[key]['comparison']['flags']
        angle=h['angle']
        angles=[] if angle is None else [angle]
        for e in edges:
            if e['query_id']==key and e['turn'] and e['query_angle'] not in angles:
                angles.append(e['query_angle'])
        item=dict(id=key,scan=h['scan'],image_id=h['image_id'],panel=site.get('panel',p.get('panel')),
                  source='../../../../'+src['source'],box=h['box'],context=site.get('context_box',
                  [max(0,x-210),max(0,y-155),min(src['width'],X+210),min(src['height'],Y+155)]),
                  angles=angles,basis=p.get('basis','No layout turn'),orientation_alternative=p.get('alternative',''),
                  scale=h['scale'],parents=[h['parent']],uncertainty=notes,group=groups[h['scan']],support=[],
                  alternatives=sorted(rivals[key.split('+')[0]]-{key}),rect=h['rect'])
        if key in gaps:
            item.update(guide=key.split('@')[0],gaps=gaps[key])
        emit(out,item)
print(len(occurrences),Counter(e['status'] for e in edges),Counter(h['status'] for e in edges for h in e['hits']))

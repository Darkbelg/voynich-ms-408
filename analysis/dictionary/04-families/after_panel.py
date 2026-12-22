"""Append only new query directions to the historical comparison panel."""
from collections import Counter
import shutil
from build_index import B, HERE
from combine import E, R, L, D, OUT, rows, table, emit

def panel():
    for name in ('occurrences.jsonl','matches.jsonl','reviews.jsonl'):
        shutil.copyfile(D/name,OUT/name)
    sources={s['scan']:s for base in (B,E) for s in rows(base/'sources.jsonl')}
    groups={int(r['scan']):r['group'] for r in table(HERE.parent/'coordination/split.csv')}
    regions={r['id']:r for r in table(L/'regions.csv')}
    sites={r['id']:r for r in rows(E/'sites.jsonl')}
    comparisons={r['site_id']:r for r in rows(E/'comparisons.jsonl')}
    existing={r['id'] for r in rows(D/'occurrences.jsonl')}
    reviews={}
    with (OUT/'reviews.jsonl').open('a') as out:
        for record in rows(OUT/'additional-reviews.jsonl'):
            reviews[record['query'],record['turn'],record['scan']]=record
            emit(out,record)
    results=list(rows(OUT/'additional-ranked.jsonl'))
    pointers={}
    turns={}
    with (OUT/'matches.jsonl').open('a') as out:
        for r in results:
            q=r['query']
            key=q['id']
            pointers[key]=q
            if r['turn']:
                turns[key]=r['query_angle']
            blocked=False
            if key in sites:
                blocked=(any(s in ('unclear','unobservable') for s in comparisons[key]['states'])
                         or q['angle'] is None or sites[key].get('duplicate')
                         or regions[q['parent']]['state']!='inspected' or 'obscured-envelope' in q['flags'])
            edge=dict(query_id=key,query_angle=r['query_angle'],turn=r['turn'],phase='post-scoring',
                      status='withheld' if blocked else r['status'],exclusions=r['exclusions'],hits=[])
            if not blocked:
                for i,h in enumerate(r['hits'],1):
                    pointers[h['id']]=h
                    check=reviews.pop((key,r['turn'],h['scan']),None)
                    hit={k:h[k] for k in ('id','angle','score','cosine','query_excess','hit_excess')}
                    hit.update(rank=i,status='unreviewed',detail='Post-scoring geometric neighbour only')
                    if check:
                        hit.update(status=check['state'],detail=check['detail'],
                                   notes=[f'../reader-{c}/notes.md' for c in check['readers']])
                    edge['hits'].append(hit)
            emit(out,edge)
    assert not reviews
    gids={k.split('@')[0] for k in pointers if k.startswith('b-')}
    guides={g['id']:g for r in rows(R/'relations.jsonl') for g in r['lines'] if g['id'] in gids}
    starts={r['query_id'] for r in results if r['query_id'].startswith('b-')}
    with (OUT/'occurrences.jsonl').open('a') as out:
        for k in sorted(pointers.keys()-existing):
            h=pointers[k]
            src=sources[h['scan']]
            p=regions[h['parent']]
            site=sites.get(k,{})
            x,y,X,Y=h['box']
            context=[max(0,x-210),max(0,y-155),min(src['width'],X+210),min(src['height'],Y+155)]
            flags=h['flags']+([h['block']] if h['block'] else [])+comparisons.get(k,{}).get('flags',[])
            angles=[] if h['angle'] is None else [h['angle']]
            if k in turns:
                angles.append(turns[k])
            item=dict(id=k,scan=h['scan'],image_id=h['image_id'],panel=site.get('panel',p['panel']),
                      source='../../../../'+src['source'],box=h['box'],context=site.get('context_box',context),
                      angles=angles,basis=p['basis'],orientation_alternative=p['alternative'],
                      scale=h['scale'],parents=[p['id']],uncertainty=flags,group=groups[h['scan']],support=[],
                      alternatives=sorted(starts-{k}) if k in starts else [],rect=h['rect'])
            if k.startswith('b-'):
                gid,loc=k.split('@')
                u,size=map(int,loc.split('+'))
                g=guides[gid]
                i=next(i for i,v in enumerate(g['body']) if v['u'][0]==u)
                item.update(guide=gid,gaps=[g['between'][(i+j)%len(g['body'])] for j in range(size-1)])
            emit(out,item)
    print('Pointers',len(existing|pointers.keys()))
    edges=list(rows(OUT/'matches.jsonl'))
    print(Counter(e['status'] for e in edges),Counter(h['status'] for e in edges for h in e['hits']))

if __name__=='__main__':
    panel()

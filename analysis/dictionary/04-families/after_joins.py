"""Append intersections on the disjoint set of new scans. Keep both reader accounts."""
from collections import defaultdict, Counter
import shutil
from combine import E, R, D, OUT, rows, emit, touches
from retrieve import unpack

def append_joins():
    for name in ('cells.jsonl','evidence.jsonl'):
        shutil.copyfile(D/name, OUT/name)
    sites={r['id']:r for r in rows(E/'sites.jsonl')}
    judgments={r['site_id']:r for r in rows(E/'comparisons.jsonl')}
    readers=defaultdict(list)
    for r in rows(E/'observations.jsonl'):
        readers[r['site_id']].append(r)
    refs=defaultdict(list)
    for site in sites.values():
        refs[site['scan']].append(site)
    for r in rows(R/'close.jsonl'):
        if r['scan'] in refs:
            refs[r['scan']].append(r)
    windows=defaultdict(list)
    singles=defaultdict(list)
    with (OUT/'catalogue.tsv').open() as meta:
        next(meta)
        for line in meta:
            if int(line.split('\t',2)[1]) in refs:
                v=unpack(line.rstrip('\n'))
                if v['scale'] in ('1','cell'):
                    windows[v['scan']].append(v)
                    if v['scale']=='1':
                        singles[v['parent']].append(v)
    counts=Counter()
    with (OUT/'cells.jsonl').open('a') as cells, (OUT/'evidence.jsonl').open('a') as evidence:
        for scan,items in sorted(refs.items()):
            for w in windows[scan]:
                if w['scale']=='cell':
                    runs=[v['id'] for v in singles[w['parent']] if touches(v['box'],w['box'])]
                    counts['pairs']+=len(runs)
                    counts['no_run_cells']+=int(not runs)
                    emit(cells,dict(id=w['id'],box=w['box'],runs=runs))
            for ref in items:
                k=ref['id']
                links=dict(id=k,scan=scan,box=ref['box'],cells=[],runs=[])
                for w in windows[scan]:
                    if touches(w['box'],ref['box']):
                        assert w['image_id']==ref.get('yale_id',ref.get('image_id'))
                        links['cells' if w['scale']=='cell' else 'runs'].append(w['id'])
                if k in sites:
                    assert len(readers[k])==2
                    links.update(comparison=judgments[k],observations=readers[k])
                else:
                    links['interval']=ref
                counts['sites' if k in sites else 'intervals']+=1
                emit(evidence,links)
    print(counts)


if __name__=='__main__':
    append_joins()

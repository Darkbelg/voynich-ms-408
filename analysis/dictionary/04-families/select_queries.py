"""Fixed development comparison panel. All measured windows remain addressable."""
import json
from build_index import B, HERE, rows
out=HERE/'development'
queries=[]
for guide,starts in [('b-s014-001-0-116',[47,58,81,110,141,173,213,245]),
                     ('b-s055-001-0-268',[35,105,122,141,172,196,231,249])]:
    for j,u in enumerate(starts):
        for size in (1,2,3):
            turns=[0,180] if j in (0,1) and size==3 else [0]
            queries.append(dict(id=f'{guide}@{u}+{size}',turns=turns))
for s in rows(B/'sites.jsonl'):
    queries.append(dict(id=s['id']))
# An external-format query on the same development ink as a three-run window.
queries.append(dict(id='external-14',scan=14,source='../../../../images/014_6v_1006087.tif',
                    box=[606,428,687,512],angles=[0,180]))
with (out/'queries.jsonl').open('x') as f:
    for q in queries:
        print(json.dumps(q),file=f)

"""Post-scoring local inspection panel. The historical test remains closed."""
from combine import E, OUT, rows, emit
with (OUT/'additional-queries.jsonl').open('x') as out:
    for size in (1,2,3):
        emit(out,dict(id=f'b-s010-001-0-340@28+{size}',turns=[0,180] if size==3 else [0]))
    for site in rows(E/'sites.jsonl'):
        emit(out,dict(id=site['id']))

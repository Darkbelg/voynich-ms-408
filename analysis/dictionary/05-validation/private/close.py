"""Integrity gate after scoring and before publication."""
from blind import *
import re
def links(p):
    origin=team if p.name=='scored.pending' else p.parent
    for ref in re.findall(r'\]\(([^)#]+)',p.read_text()):
        if (origin/ref).resolve()==team/'scored.md' and (here/'scored.pending').exists():continue
        if not ref.startswith('https://'): assert (origin/ref).exists(),(p,ref)
for p in [here/'cases.md',here/'release-notes.md',here/'scored.pending' if (here/'scored.pending').exists() else team/'scored.md']:
    links(p)
for name in ['input','returns','masked','votes']:
    for line in (here/(name+'.sha256')).read_text().splitlines():
        sha,path=line.split(maxsplit=1)
        assert hashlib.sha256((team/path).read_bytes()).hexdigest()==sha,path
notes=rows(here/'scores.csv')
assert len(notes)==len(set(a['code'] for a in notes))==324
assert len(set(a['query'] for a in notes if a['role']=='first'))==64
assert len(rows(here/'unsupported.csv'))==320
for a in notes:
    assert a['image_id']==src[int(a['scan'])]['image_id']
    assert a['target_image']==src[int(a['target_scan'])]['image_id']
    if a['role']!='repeat':
        u,v,U,V=json.loads(a['rect'])
        assert Image.open(here/'cards'/(a['code']+'B.png')).size==(U-u,V-v)
        assert (team/a['target_view']).exists()
for path in ('groups.csv','scales.csv','strata.csv'):
    totals=rows(here/path)
    assert sum(int(r['n']) for r in totals)==324
    for r in totals:
        assert sum(int(r[c]) for c in ('supported','failed','unresolved','no-return'))==int(r['n'])
        if r['role']=='first':
            assert sum(int(r[c]) for c in ('win','loss','tie','indeterminate'))==int(r['n'])
print('All 324 comparisons, 648 votes, manifests, target references, report links and subtotals accounted for.')

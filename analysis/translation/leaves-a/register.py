"""Generate the folio-order record from independent observations and direct photograph checks."""
import sys
sys.dont_write_bytecode=True
from yale import *
from collections import Counter
notes={int(row.split()[0]):row.split(' ',2)[1:] for row in (D/'observations.txt').read_text().splitlines()}
specific={int(row.split()[0]):row.split(' ',5)[1:] for row in (D/'decisions.txt').read_text().splitlines()}
assert list(notes)==list(drawings) and len(notes)==238
assert set(specific)<=notes.keys()
files=[]
for rec in read(A/'dictionary/10-review/corpus/sources.csv'):
    n=rec['order']
    if n not in set(r['scan'] for r in drawings.values()):continue
    ix=original[n]
    assert rec['sha256']==ix['sha256']==sha(A.parent/ix['file'])
    files.append({**rec,'file':'../../../'+ix['file']})
save('sources.tsv',files)
out=[]
for n,r in drawings.items():
    c,note=notes[n]
    p,x,y,w,h=full(n)
    if n in specific:
        count,strength,kind,points,note=specific[n]
        coords=[]
        for point in points.split(';'):
            u,v=map(int,point.split(','))
            assert 0<u<w and 0<v<h,(n,u,v,w,h)
            coords.append(f'{x+u},{y+v}')
        loc=' '.join(coords)
    else:
        count,strength,kind,loc='-','reject',dict(B='branches',L='single or lobed',R='root or bare')[c],''
    view=f"../../herbal-index/views/{r['id']}.jpg"
    out.append(dict(**r,approx_site_xy=loc,count=count,strength=strength,structure=kind,
                    primary_count=count.split('+')[0] if strength=='strong' else '',
                    notes=note,source='Yale crop' if n in specific else 'indexed view',
                    local='../../../'+original[r['scan']]['file'],yale=original[r['scan']]['yale_original_url'],
                    view=view,view_sha256=sha(D/view)))
save('leaves.tsv',out)
print(Counter(r['strength'] for r in out))
for r in out:
    if r['strength']=='strong':print(*(r[k] for k in ('id','folio','scan','count','approx_site_xy')))
for r in out:
    assert (r['strength']=='reject')==(r['count']=='-')
    if r['count']!='-' and not r['count'].endswith('+'):
        assert len(r['count'].split('+'))==len(r['approx_site_xy'].split()),r
assert len(out)==len(set(r['id'] for r in out))==238

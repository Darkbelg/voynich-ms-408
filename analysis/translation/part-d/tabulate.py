from inspect_pages import here,ids,groups,csv
from collections import Counter
notes={int(i):dict(zip(('class','confidence','base','extent','observation'),rest)) for i,*rest in (s.split(' ',5) for s in (here/'notes.txt').read_text().splitlines())}
assert set(notes)=={int(r['id'][1:]) for r in ids}=={i for g in groups for i in g}
assert len(notes)==len(ids)==63
out=[]
for r in ids:
    i=int(r['id'][1:])
    detail=next(str(g[0])+'.jpg' for g in groups if i in g)
    assert (here/detail).is_file()
    out.append(dict(**r,**notes[i],view=detail))
with (here/'observations.tsv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=out[0].keys(),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(out)
for page in ('175','176','177',''):
    rows=[r for r in out if not page or page==r['scan']]
    print(page,len(rows),Counter(r['class'] for r in rows),Counter((r['class'],r['confidence']) for r in rows))

"""Align the saved photographic reading to the book after checking its digest."""
from pathlib import Path
import csv,hashlib
D=Path(__file__).resolve().parent
A=D.parents[1]
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
for row in (D/'before.sha256').read_text().splitlines():
    digest,name=row.split()
    assert sha(D/name)==digest
def read(p):
    with p.open('r',encoding='utf-8-sig',newline='') as f:
        yield from csv.DictReader(f,delimiter=',' if p.suffix=='.csv' else '\t')
def save(name,rows):
    with (D/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
inventory=A/'dictionary/10-review/visual/symbols/current'
index={r['order']:r for r in read(A.parent/'index.csv')}
src=[]
for r in read(A/'dictionary/10-review/corpus/sources.csv'):
    if r['order'] not in {'83','202'}:continue
    ix=index[r['order']]
    assert r['sha256']==ix['sha256']==sha(A.parent/ix['file'])
    src.append({**r,'file':'../../../'+ix['file']})
save('sources.tsv',src)
ixs=[str(n) for n in [*range(83010001,83010025),*range(83011001,83011006),*range(202015001,202015010)]]
others=[str(n) for n in [83013002,83013003,83015001,83015002,83015003,202016001]]
loc={r['ink']:r for r in read(inventory/'locations.tsv') if r['ink'] in ixs+others}
words={r['word']:r for r in read(inventory/'words.tsv') if r['word'] in {v['word'] for v in loc.values()}}
out=[]
def emit(ink,local='',guide='',bounds=''):
    r=loc[ink]
    w=words[r['word']]
    out.append(dict(local=local,guide=guide,estimated_x=bounds,**r,before_word=w['before'],after_word=w['after']))
for ink,row in zip(ixs,(x for x in read(D/'independent.tsv') if x['part']!='stem'),strict=True):
    assert row['scan']==loc[ink]['scan']
    a,b=map(int,row['x_extent'].split())
    left,top,right,bottom=map(int,loc[ink]['box'].split())
    assert max(a,left)<min(b,right)
    emit(ink,row['local'],row['guide'],row['x_extent'])
for ink in others:emit(ink)
save('alignment.tsv',out)
print(len(ixs),'first readings aligned,',len(others),'comparanda')

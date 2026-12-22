"""Align prior observations with the current inventory, including bordering positions."""
import csv,hashlib,sys
from pathlib import Path
sys.dont_write_bytecode=True
from region import D,regions
A=D.parents[1]
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
for row in (D/'initial.sha256').read_text().splitlines():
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
    if r['order'] not in {'138','155'}:continue
    ix=index[r['order']]
    assert r['sha256']==ix['sha256']==sha(A.parent/ix['file'])
    src.append({**r,'file':'../../../'+ix['file']})
save('sources.tsv',src)
obs={r['ink']:r for r in read(D/'initial.tsv')}
keys=set()
for region,cl in zip(regions(),read(D/'clusters.tsv'),strict=True):
    scan,row,first,last,*box=region
    assert ' '.join(map(str,box))==cl['aggregate_x1_y1_x2_y2']
    for n in range(first,last+1):
        ink=str(scan*10**6+row*1000+n)
        assert ink in obs
    keys.update(str(scan*10**6+row*1000+n) for n in range(max(first-2,1),last+3))
loc=[r for r in read(inventory/'locations.tsv') if r['ink'] in keys]
words={r['word']:r for r in read(inventory/'words.tsv') if r['word'] in {v['word'] for v in loc}}
out=[]
for r in loc:
    ink=r['ink']
    w=words[r['word']]
    if ink in obs:
        a,b=[int(obs[ink][s]) for s in ('x_left','x_right')]
        left,top,right,bottom=map(int,r['box'].split())
        assert max(a,left)<min(b,right)
    out.append(dict(first_reading=obs.get(ink,{}).get('guide',''),**r,before_word=w['before'],after_word=w['after']))
assert set(obs)<={r['ink'] for r in out}
save('alignment.tsv',out)
print(len(obs),'first readings aligned,',len(out)-len(obs),'neighbours')
# Horizontal span from the left rim of the first extra cup to the left edge
# of the following low lobe, both from the saved initial estimates.
measurements=[]
for region,cl in zip(regions(),read(D/'clusters.tsv'),strict=True):
    scan,row,first,last,*box=region
    a=str(scan*10**6+row*1000+first+1)
    b=str(scan*10**6+row*1000+last-1)
    left,right=int(obs[a]['x_left']),int(obs[b]['x_left'])
    measurements.append(dict(scan=scan,span=cl['span'],estimated_cups=cl['cups_between'],start=a,stop=b,
                             first_cup_left=left,low_lobe_left=right,span_px=right-left))
save('widths.tsv',measurements)

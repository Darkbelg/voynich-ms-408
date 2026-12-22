"""Preserve local metadata and current assignments that overlap the requested windows."""
import csv,hashlib
from pathlib import Path
here=Path(__file__).resolve().parent
root=here.parents[2]
review=root/'analysis/dictionary/10-review'
current=review/'visual/symbols/current'
boxes={102:(1510,565,1970,790),131:(4160,2540,4450,2790),172:(770,1000,1240,1210)}
def read(f):
    with open(f,newline='') as stream:
        return list(csv.DictReader(stream,delimiter=',' if f.suffix=='.csv' else '\t'))
def save(file,rows):
    with open(here/file,'w',newline='') as stream:
        t=csv.DictWriter(stream,fieldnames=rows[0],delimiter='\t',lineterminator='\n')
        t.writeheader()
        t.writerows(rows)
s=[]
index={r['order']:r for r in read(root/'index.csv')}
for r in read(review/'corpus/sources.csv'):
    if int(r['order']) in boxes:
        assert index[r['order']].items() <= r.items()
        with open(root/r['file'],'rb') as f:
            assert hashlib.file_digest(f,'sha256').hexdigest()==r['sha256']
        s.append(dict(r,file='../../../'+r['file']))
save('sources.tsv',s)
W={r['word']:r for r in read(current/'words.tsv') if int(r['scan']) in boxes}
held={r['ink'] for r in read(current/'held.tsv')}
K={r['code'] for r in read(current/'key.tsv')}
records=[]
for r in read(current/'locations.tsv'):
    scan=int(r['scan'])
    if scan not in boxes:continue
    a,b,c,d=boxes[scan]
    x,y,x2,y2=map(int,r['box'].split())
    if x>c or x2<a or y>d or y2<b:continue
    w=W[r['word']]
    assert r['code'] in K or not r['code']
    records.append(dict(r,held=int(r['ink'] in held),before_word=w['before'],after_word=w['after']))
save('book.tsv',records)

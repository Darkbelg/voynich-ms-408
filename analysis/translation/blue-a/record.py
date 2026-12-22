"""Compare the five photographed passages with current book locations."""
import csv,hashlib
from pathlib import Path
here=Path(__file__).resolve().parent
root=here.parents[2]
review=root/'analysis/dictionary/10-review'
current=review/'visual/symbols/current'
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
    if int(r['order']) in (46,111):
        assert index[r['order']].items() <= r.items()
        with open(root/r['file'],'rb') as f:
            assert hashlib.file_digest(f,'sha256').hexdigest()==r['sha256']
        s.append(dict(r,file='../../../'+r['file']))
save('source.tsv',s)
W={r['word']:r for r in read(current/'words.tsv') if r['scan'] in ('46','111')}
held={r['ink'] for r in read(current/'held.tsv')}
K={r['code'] for r in read(current/'key.tsv')}
records=[]
first={r['ink']:r for r in read(here/'first.tsv')}
boxes={r['ink']:r['box'] for r in read(here/'boxes.tsv')}
for r in read(current/'locations.tsv'):
    scan=int(r['scan'])
    if scan not in (46,111):continue
    x,y,x2,y2=map(int,r['box'].split())
    if not any(x<=a+425 and x2>=a and y<=b+230 and y2>=b for a,b in ([(1360,475),(1220,860)] if scan==46 else [(280,475),(930,1050),(470,1480)])):continue
    w=W[r['word']]
    assert r['code'] in K or not r['code']
    records.append(dict(r,held=int(r['ink'] in held),before_word=w['before'],after_word=w['after']))
save('context.tsv',records)
paired=[]
for r in records:
    if r['ink'] in first:
        assert r['box']==boxes[r['ink']]
        paired.append(dict(first[r['ink']],**r))
assert len(paired)==28
save('paired.tsv',paired)

"""Publish original book boxes and sources beside the initial visual notes."""
import csv, hashlib
from pathlib import Path
here = Path(__file__).resolve().parent
root = here.parents[2]
review = root/'analysis/dictionary/10-review'
current = review/'visual/symbols/current'
boxes = { 'A':(130,3530,1450,3836,1923), 'B':(130,5501,2042,5759,2283), 'C':(130,5610,1374,5691,1652), 'D':(131,4275,1543,4401,1887), 'E':(132,704,2394,943,2644) }
def read(f):
    with open(f, newline='') as stream:
        return list(csv.DictReader(stream, delimiter=',' if f.suffix=='.csv' else '\t'))
def save(f,data):
    with (here/f).open('w',newline='') as stream:
        writer=csv.DictWriter(stream, fieldnames=data[0], delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(data)
sources = []
index = {r['order']:r for r in read(root/'index.csv')}
for r in read(review/'corpus/sources.csv'):
    if int(r['order']) not in {130,131,132}: continue
    assert index[r['order']].items() <= r.items()
    with (root/r['file']).open('rb') as t:
        assert hashlib.file_digest(t,'sha256').hexdigest()==r['sha256']
    sources.append(dict(r,file='../../../'+r['file']))
save('sources.tsv',sources)
links = dict(A1=(130060011,4),A2=(130061001,4),A3=(130061005,3),B1=(130089005,2),B2=(130089007,4),B3=(130090001,2),C1=(130116005,3),C2=(130117001,2),D1=(131154001,3),D2=(131155001,2),E1=(132010007,3),E2=(132010010,3))
which = {str(start+i):name for name,(start,n) in links.items() for i in range(n)}
words = {r['word']:r for r in read(current/'words.tsv') if r['scan'] in {'130','131','132'}}
held = {r['ink'] for r in read(current/'held.tsv')}
key = {r['code'] for r in read(current/'key.tsv')}
records=[]
for r in read(current/'locations.tsv'):
    if r['scan'] not in {'130','131','132'}: continue
    x,y,x2,y2 = map(int,r['box'].split())
    for case,(scan,x1,y1,x3,y3) in boxes.items():
        if scan!=int(r['scan']) or not(x<=x3 and y<=y3 and x2>=x1 and y2>=y1): continue
        w=words[r['word']]
        assert not r['code'] or r['code'] in key
        records.append(dict(case=which.get(r['ink'],case+'-edge'),**r,held=int(r['ink'] in held),before_word=w['before'],after_word=w['after']))
assert set(which) <= {r['ink'] for r in records}
save('book.tsv',records)

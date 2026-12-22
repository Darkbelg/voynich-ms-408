import csv,hashlib
from pathlib import Path
here=Path(__file__).resolve().parent
root=here.parents[2]
review=root/'analysis/dictionary/10-review'
current=review/'visual/symbols/current'
boxes={102:(880,610,1280,780),172:(530,575,985,740),61:(1430,1030,1830,1190)}
surrounds={102:(885,555,1333,798),172:(525,525,1033,722),61:(1366,1007,1830,1190)}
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
    x,y,x2,y2=map(int,r['box'].split())
    def match(box):
        a,b,c,d=box
        return not (x>c or x2<a or y>d or y2<b)
    if not match(surrounds[scan]) and not match(boxes[scan]): continue
    w=W[r['word']]
    assert r['code'] in K or not r['code']
    records.append(dict(r,held=int(r['ink'] in held),before_word=w['before'],after_word=w['after'],target=int(match(boxes[scan]))))
save('book.tsv',records)
lines={'102A':(102002001,9),'102B':(102003001,7),'102C':(102004001,8),'172A':(172002001,12),'172B':(172003001,10),'172C':(172004001,13),'61A':(61008030,4),'61B':(61010030,9),'61C':(61011030,8)}
L={r['ink']:r for r in records}
mapping=[]
first=read(here/'first.tsv')
for label,(ink,n) in lines.items():
    group=[r for r in first if r['line']==label]
    assert len(group)==n,(label,len(group))
    for j,r in enumerate(group):
        row=L[str(ink+j)]
        mapping.append(dict(r,ink=row['ink'],box=row['box'],word=row['word'],book=row['code'],tip=row['variant'],slants=row['slants'],return_variant=row['return_variant'],target=row['target']))
assert len(mapping)==len(first)
save('paired.tsv',mapping)

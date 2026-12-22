from pathlib import Path
import csv,collections
here=Path(__file__).parent.resolve()
def read(p):
    with open(here/p) as f:return list(csv.DictReader(f,delimiter='\t'))
B=read('boxes.tsv')
R=read('read.tsv')
assert [r['id'] for r in R] == [b['id'] for b in B]
assert len(R)==len(set(r['id'] for r in R))==109
for r in R:
    assert r['class'] in {'blade','root','both','other'}
    assert r['observation']
with open(here/'observations.tsv','w') as f:
    writer=csv.DictWriter(f, fieldnames=['id','scan','box','class','form','confidence','observation'], delimiter='\t',lineterminator='\n')
    writer.writeheader()
    for b,r in zip(B,R):writer.writerow(dict(b,**r))
out=read('observations.tsv')
for c in ['178','179','180','181','182','all']:
    rows=[r for r in out if r['scan']==c or c=='all']
    print(c,len(rows),collections.Counter(r['class'] for r in rows),collections.Counter(r['form'] for r in rows))
print(collections.Counter((r['class'],r['confidence']) for r in out))

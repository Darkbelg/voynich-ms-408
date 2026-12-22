"""Reconcile the frozen observations with the current shared inventory exports."""
from pathlib import Path
import csv,hashlib
D=Path(__file__).resolve().parent
A=D.parent.parent
CUR=A/'dictionary/10-review/visual/symbols/current'
GUIDE=A/'dictionary/10-review/visual/reader-guide'
LATE=A/'parallel/review/late-guide'
def rows(f):
    with f.open() as stream:yield from csv.DictReader(stream,delimiter='\t')
def export(name, data):
    with (D/(name+'.tsv')).open('w') as stream:
        writer=csv.DictWriter(stream,fieldnames=data[0],delimiter='\t',lineterminator='\n')
        writer.writeheader()
        writer.writerows(data)
sources=[]
for r in rows(A/'grounding/sources.tsv'):
    if int(r['order']) not in (88,202):continue
    r['file']='../'+r['file']
    assert hashlib.sha256((D/r['file']).read_bytes()).hexdigest()==r['sha256']
    sources.append(r)
export('sources',sources)
for line in (D/'first.sha256').read_text().splitlines():
    digest,filename=line.split()
    assert hashlib.sha256((D/filename).read_bytes()).hexdigest()==digest
scans=range(88012003,88012021),range(202016024,202016044),range(202039020,202039036)
ids=set().union(*scans)
locations=[r for r in rows(CUR/'locations.tsv') if int(r['ink']) in ids]
assert len(ids)==len(locations)
assert all(r['status']=='form' and not r['aliases'] and not r['part'] and r['tentative']=='0' for r in locations)
assert not ids & {int(r['ink']) for r in rows(CUR/'held.tsv')}
assert {r['code'] for r in locations} <= {r['code'] for r in rows(CUR/'key.tsv')}
export('inspected',locations)
words={r['word'] for r in locations}
export('runs',[{k:r[k] for k in ('scan','word','folio','segment','before','after','ink','box')} for r in rows(CUR/'words.tsv') if r['word'] in words])
loc={int(r['ink']):r for r in locations}
def get(ink,length):return [(r['code'],r['variant'],r['slants']) for i in range(ink,ink+length) for r in [loc[i]]]
assert get(88012011,4)==get(202016033,4)==get(202039029,4)
assert get(88012015,3)==get(202016030,3)==get(202039026,3)
for p,q in ((88012014,88012015),(202016032,202016033),(202039028,202039029)):
    print(p,q,int(loc[q]['box'].split()[0])-int(loc[p]['box'].split()[2]))

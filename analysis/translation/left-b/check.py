"""Verify the frozen first reading, primary source and current book references for f69v."""
import csv
from pathlib import Path
import hashlib
import re
D=Path(__file__).resolve().parent
A=D.parent.parent
CUR=A/'dictionary/10-review/visual/symbols/current'
GUIDE=A/'dictionary/10-review/visual/reader-guide'
def rows(f):
    with f.open() as stream:yield from csv.DictReader(stream,delimiter='\t')
def export(name, data):
    with (D/(name+'.tsv')).open('w') as stream:
        writer=csv.DictWriter(stream,fieldnames=data[0],delimiter='\t',lineterminator='\n')
        writer.writeheader()
        writer.writerows(data)
def sha(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()
for line in (D/'first.sha256').read_text().splitlines():
    digest,filename=line.split()
    assert sha(D/filename)==digest
source,=[r for r in rows(A/'grounding/sources.tsv') if r['order']=='126']
source['file']='../'+source['file']
assert sha(D/source['file'])==source['sha256']
assert source['sha256'] in (A.parent/'index.csv').read_text().splitlines()[126]
export('sources',[source])
segments={'A0':72,'A1':71,'A2':70,'A3':69,'B0':52,'B1':53,'B2':54,'B3':55}
ids={f'126{s:03d}01':k for k,s in segments.items()}
locations=[dict(id=ids[r['word']],**r) for r in rows(CUR/'locations.tsv') if r['word'] in ids]
assert len(locations)==42 and all(r['scan']=='126' and r['status']=='form' and not r['part'] and r['tentative']=='0' for r in locations)
assert [(r['ink'],r['aliases']) for r in locations if r['aliases']]==[('126072003','126072004')]
assert not {r['ink'] for r in locations} & {r['ink'] for r in rows(CUR/'held.tsv')}
assert {r['code'] for r in locations} <= {r['code'] for r in rows(CUR/'key.tsv')}
export('inspected',locations)
runs=[]
for r in rows(CUR/'words.tsv'):
    if r['word'] not in ids:continue
    marks=[m for m in locations if m['word']==r['word']]
    assert r['ink'].split()==[m['ink'] for m in marks]
    assert all(not m['variant'] for m in marks if m['code']=='G3')
    runs.append(dict(id=ids[r['word']],**{k:r[k] for k in ('scan','word','folio','segment','before','after','ink','original_ink','box','rotation')},codes=' '.join(m['code'] for m in marks)))
assert len(runs)==8
export('runs',sorted(runs,key=lambda r:r['id']))
files=[GUIDE/f for f in ('definitions.tsv','key.png','variants.png')]+[CUR/f for f in ('locations.tsv','words.tsv','held.tsv','key.tsv')]
(D/'inputs.sha256').write_text(''.join(f'{sha(f)}  ../../{f.relative_to(A)}\n' for f in files))
for md in D.glob('*.md'):
    for path in re.findall(r'\]\(([^)#]+)',md.read_text()):
        if not path.startswith('https://'): assert (D/path).exists(),path
print('Verified',len(runs),'runs,',len(locations),'locations, one joined alias, source and first reading.')

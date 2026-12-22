"""Verify the frozen observations and source, then export book references."""
import csv, hashlib, re
from pathlib import Path
D=Path(__file__).resolve().parent
A=D.parent.parent
V=A/'dictionary/10-review/visual'
C=V/'symbols/current'
def sha(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()
def rows(f):
    with f.open() as stream:yield from csv.DictReader(stream,delimiter='\t')
def export(name,data):
    with (D/(name+'.tsv')).open('w') as stream:
        writer=csv.DictWriter(stream,fieldnames=data[0],delimiter='\t',lineterminator='\n')
        writer.writeheader()
        writer.writerows(data)
for line in (D/'first.sha256').read_text().splitlines():
    digest,filename=line.split()
    assert sha(D/filename)==digest
source,=[r for r in rows(A/'grounding/sources.tsv') if r['order']=='131']
source['file']='../'+source['file']
assert sha(D/source['file'])==source['sha256']
assert source['sha256'] in (A.parent/'index.csv').read_text().splitlines()[131]
export('sources',[source])
lookup=dict(zip('13112801 13112901 13112902 13112903 13113001 13113002'.split(),'PABCDE'))
locations=[dict(name=lookup[r['word']],**r) for r in rows(C/'locations.tsv') if r['word'] in lookup]
assert len(locations)==25 and all(r['scan']=='131' and r['status']=='form' and not r['part'] and not r['aliases'] and r['tentative']=='0' for r in locations)
assert not {r['ink'] for r in locations} & {r['ink'] for r in rows(C/'held.tsv')}
assert {r['code'] for r in locations} <= {r['code'] for r in rows(C/'key.tsv')}
assert [(r['ink'],r['slants']) for r in locations if r['code']=='G13']==[('131130001','2')]
export('inspected',locations)
runs=[]
for r in rows(C/'words.tsv'):
    if r['word'] not in lookup: continue
    marks=[m for m in locations if m['word']==r['word']]
    assert r['ink'].split()==[m['ink'] for m in marks]
    runs.append(dict(name=lookup[r['word']],**{k:r[k] for k in ('scan','word','folio','segment','before','after','ink','original_ink','box','rotation')},codes=' '.join(m['code'] for m in marks)))
assert len(runs)==6
export('runs',runs)
files=[V/'reader-guide'/f for f in ('definitions.tsv','key.png','variants.png')]+[C/f for f in ('locations.tsv','words.tsv','held.tsv','key.tsv')]
(D/'inputs.sha256').write_text(''.join(f'{sha(f)}  ../../{f.relative_to(A)}\n' for f in files))
for md in D.glob('*.md'):
    for path in re.findall(r'\]\(([^)#]+)',md.read_text()):
        if not path.startswith('https://'): assert (D/path).exists(),path
print('Verified',len(runs),'runs,',len(locations),'locations, source and first reading.')

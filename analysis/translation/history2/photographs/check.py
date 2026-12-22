"""Reconcile coordinates only after recording the photographic observations."""
from pathlib import Path
import csv
import hashlib
import io
import sys
here = Path(__file__).resolve().parent
root = here.parents[3]
def read(path,delimiter='\t'):
    with path.open(encoding='utf-8-sig',newline='') as f:
        yield from csv.DictReader(f,delimiter=delimiter)
def publish(name,columns,lines):
    s = io.StringIO()
    w = csv.writer(s,delimiter='\t',lineterminator='\n')
    w.writerow(columns.split())
    w.writerows(lines)
    if '--check' in sys.argv:
        assert (here/name).read_text()==s.getvalue()
    else:
        (here/name).write_text(s.getvalue())
assert hashlib.sha256((here/'choices.tsv').read_bytes()).hexdigest()=='c59f568c790c0678cf5ec4d0d8f59206af73333656b424864fc956f86af0eb2b'
assert hashlib.sha256((here.parent/'evidence.tsv').read_bytes()).hexdigest()=='03754e3505a49d18bb68b377f497fe97024a9e97a03cf5d449af516d9e8da785'
ids = 'F062 F126 F004 F104 F219 F233 F108 F232 F129 F127 F102 F231'.split()
targets = {r['id']:(r['folio'],r['scan'],r['box']) for r in read(root/'analysis/herbal-index/voynich.tsv') if r['id'] in ids}
photos = {r['order']:r for r in read(root/'index.csv',',')}
for scan in set(t[1] for t in targets.values()):
    r=photos[scan]
    with (root/r['file']).open('rb') as f:
        assert hashlib.file_digest(f,'sha256').hexdigest()==r['sha256']
drawings=[]
for id in ids:
    folio,scan,box=targets[id]
    r=photos[scan]
    drawings.append([id,folio,scan,box,r['file'],r['yale_original_url'],r['sha256']])
publish('drawings.tsv','drawing folio scan box local url sha256',drawings)
obs=list(read(here/'ink-observations.tsv'))
inks={r['ink'] for r in obs}
assert len(obs)==len(inks)
points={}
for r in read(root/'analysis/dictionary/10-review/visual/symbols/current/locations.tsv'):
    if r['ink'] in inks:
        points.setdefault(r['ink'],set()).add((r['scan'],r['aliases'],r['box']))
rows=[]
for r in obs:
    id=r['drawing']
    folio,scan,box=targets[id]
    [(s,aliases,coords)]=points[r['ink']]
    assert s==scan
    photo=photos[scan]
    rows.append([id,folio,scan,r['ink'],aliases,coords,r['reading'],r['observation'],photo['file'],photo['yale_original_url']])
publish('ink.tsv','drawing folio scan ink aliases box reading observation local url',rows)
print(len(drawings),'drawings,',len(rows),'ink locations, checksums verified')

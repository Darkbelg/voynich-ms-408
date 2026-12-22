"""Compare frozen scan order, sources, nomination coordinates and PNG hashes."""
import csv, json, hashlib
from pathlib import Path
assert __debug__
blob=Path('independent.json').read_bytes()
assert hashlib.sha256(blob).hexdigest()=='94142177ec415070d1fb941320321a2e085b089ffe572e2ead1a7ef9c32e3132'
register=json.loads(blob)
sheets=list(csv.DictReader(open('../shape/scans.csv')))
noms=list(csv.DictReader(open('../shape/nominations.csv')))
assert len(sheets)==len(register)==len(set(s['sheet'] for s in sheets))==28
assert len(noms)==len(set(n['id'] for n in noms))
expected=[]
for s,r in zip(sheets,register):
    y=r['index']
    assert s['sheet'].strip()
    assert s==dict(sheet=s['sheet'],scan=str(r['scan']),group=r['group'],folio=y['yale_label'],
                   file_from_root=y['file'],url=y['yale_original_url'],institution='Yale University Library, Beinecke MS 408',
                   local_date='2026-12-17',image_id=y['image_id'],sha256=y['sha256'],
                   x0='200',y0='100',x1=str(int(y['width'])-200),y1='1100',count=str(len(r['original'])),sheet_sha256=r['sha'])
    expected.extend((r['scan'],r['group'],card,x,y) for card,(x,y) in enumerate(r['original'],1))
assert len(noms)==len(expected)
for n,(scan,group,card,x,y) in zip(noms,expected):
    assert n['id'].strip()
    assert n==dict(id=n['id'],scan=str(scan),group=group,card=str(card),x=str(x),y=str(y))
print('All 28 scan records, crop bounds, counts, sheet hashes, nomination positions and card order agree.')
print('Opaque identifiers checked for uniqueness. No selector or judge data used.')

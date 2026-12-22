"""Reconcile the frozen observations with current book locations."""
from pathlib import Path
from hashlib import sha256
import csv

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
VIS = ROOT/'analysis/dictionary/10-review/visual'
CURRENT = VIS/'symbols/current'
GUIDE = VIS/'reader-guide'
SITES = {52:'E0',53:'E1',54:'E2',55:'E3',69:'W3',70:'W2',71:'W1',72:'W0'}
for row in (HERE/'FIRST.sha256').read_text().splitlines():
    digest, filename = row.split()
    assert sha256((HERE/filename).read_bytes()).hexdigest() == digest

def rows(filename):
    with (CURRENT/(filename+'.tsv')).open() as fp:
        for record in csv.DictReader(fp,delimiter='\t'):
            if record.get('scan','126')=='126':
                yield record

key = {r['code'] for r in rows('key')}
held = {r['ink']:r for r in rows('held')}
runs = {r['word']:r for r in rows('words') if int(r['segment']) in SITES}
assert len(runs)==8
outputs = []
for r in rows('locations'):
    if int(r['segment']) not in SITES:
        continue
    word = runs[r['word']]
    assert r['code'] in key
    assert r['ink'] in word['ink'].split()
    output = dict(site=SITES[int(r['segment'])], **r,
                  held=held.get(r['ink'],{}).get('note',''),run_box=word['box'],
                  run_status=word['status'],run_rotation=word['rotation'])
    outputs.append(output)
with (HERE/'book.tsv').open('w') as fp:
    writer=csv.DictWriter(fp,fieldnames=outputs[0].keys(),delimiter='\t',lineterminator='\n')
    writer.writeheader()
    writer.writerows(outputs)
files = [ROOT/'index.csv', *[GUIDE/p for p in ('definitions.tsv','key.png','variants.png')],
        *[CURRENT/(p+'.tsv') for p in ('locations','words','key','held')]]
with (HERE/'inputs.sha256').open('w') as fp:
    for source in files:
        fp.write(sha256(source.read_bytes()).hexdigest()+'  ../../../'+str(source.relative_to(ROOT))+'\n')
print(len(outputs), 'book locations')

"""List the thumbnails screened and verify originals used for comparisons."""
from pathlib import Path
import csv
import hashlib
import re

here = Path(__file__).resolve().parent
root = here.parents[3]
atlas = root / 'analysis/herbal-index'

def rows(path):
    with path.open() as stream:
        return list(csv.DictReader(stream, delimiter=',' if path.suffix=='.csv' else '\t'))

seen = set()
def add(code, reviewed, folio, box, author, day, version, path, url, digest):
    local = root / path.split('#')[0]
    assert local.is_file(), local
    if reviewed and local not in seen:
        assert hashlib.sha256(local.read_bytes()).hexdigest() == digest, local
        seen.add(local)
    writer.writerow([code, 'original' if reviewed else 'thumbnail', folio, box, author, day,
                     version, '../../../../'+path, url, digest])

with (here/'sources.tsv').open('w') as stream:
    writer = csv.writer(stream, delimiter='\t', lineterminator='\n')
    writer.writerow('id view location box institution retrieved version original url sha256'.split())
    yale = {r['order']:r for r in rows(root / 'analysis/dictionary/10-review/corpus/sources.csv')}
    for r in rows(atlas/'voynich.tsv'):
        code = r['id']
        if code.startswith('H') or code in {'F177','F178','F179','F180','F186','F191'}:
            y = yale[r['scan']]
            add(code, code.startswith('F') or code in {'H003','H011','H028','H029','H051'},
                r['folio'], r['box'], y['institution'], y['retrieved'], y['status'], r['image'],
                y['yale_original_url'], y['sha256'])
    hist = {r['id']:r for r in rows(atlas/'sources.tsv')}
    plants = rows(atlas/'plants.tsv')
    first = [r for r in plants if re.search('tussilag|petasit|farfar|coltsfoot|butterbur',str(r),re.I)]
    second = [r for r in plants if re.search('aconit|mallow|monkshood|malva|ricinus|castor',
                                              r['label']+r['common']+r['taxon'],re.I)][:30]
    for r in first+second:
        code = r['id']
        h = hist[code]
        add(code, code in {'marciana-0311','auslasser-166r','marciana-0785','m873-147-03','jac-0058','jac-0169'},
            r['location'], r['box'], h['institution_or_author'], h['retrieved'], h['version_or_location'],
            h['original'], h['url'], h['sha256'])
print(len(seen), 'originals checked')

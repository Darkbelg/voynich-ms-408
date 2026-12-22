"""Write a fixed leaf split from the catalogue, without accessing the text or the ratings."""
import csv, hashlib, re
from pathlib import Path
base = Path(__file__).resolve().parent
def leaf(folio):
    return int(re.match('f([0-9]+)', folio)[1])
with (base.parents[1]/'Historical plant matches.csv').open(encoding='utf-8-sig') as file:
    rows = list(csv.DictReader(file))
original = {2,3,9,41,47}
eligible = {leaf(r['Folio']) for r in rows if r['Section']=='Herbal'} - original
key = lambda n: hashlib.sha256(f'qualities-1420-{n}'.encode()).digest()
reserved = set(sorted(eligible, key=key)[:round(len(eligible)/3)])
with (base/'split.csv').open('w') as stream:
    writer=csv.writer(stream)
    writer.writerow(['folio','split'])
    for f,section in dict.fromkeys((r['Folio'],r['Section']) for r in rows if r['Taxon']):
        writer.writerow([f, 'transfer' if section=='Fragment' else 'reserved' if leaf(f) in reserved else 'discovery'])

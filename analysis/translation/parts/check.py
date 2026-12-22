"""Check the frozen prediction, links, embedded gallery and published quantities."""
import base64,csv,gzip,hashlib,json,re
from collections import Counter
from pathlib import Path
D=Path(__file__).resolve().parent
def table(name):
    with (gzip.open if name.endswith('.gz') else open)(D/name,'rt') as f:
        return list(csv.DictReader(f,delimiter='\t'))
assert hashlib.sha256((D/'predictions.md').read_bytes()).hexdigest()==(D/'frozen.sha256').read_text().split()[0]
for link in re.findall(r'\]\(([^)]+)\)',(D/'README.md').read_text()):
    if not link.startswith('http'):assert (D/link.split('#')[0]).is_file(),link
exact=table('occurrences.tsv')
assert Counter(r['query'] for r in exact)=={'six':64,'four':3855,'six+four':7,'four+six':4}
assert len({r['scan'] for r in exact if r['query']=='six+four' and r['strict']=='1'})==6
assert sum(r['query']=='four' and r['scan']=='74' for r in exact)==21
whole=table('whole.tsv')
assert len(whole)==len({r['whole_ink'] for r in whole})==5447
assert sum(r['expanded_four']=='1' for r in whole)==3837
gallery=(D/'index.html').read_text()
encoded=re.search("atob\\('([^']+)'",gallery)[1]
data,urls=json.loads(gzip.decompress(base64.b64decode(encoded)))
assert len(data)==len(exact)+len(whole)+len(table('one-edit.tsv.gz'))
for scan,(label,local,original,*_) in urls.items():
    assert (D/local).is_file()
    assert (D/f'../../parallel/plates/{int(scan):03d}.jpg').is_file()
    assert original.startswith('https://collections.library.yale.edu/')
for r in table('photos.tsv'):
    assert hashlib.sha256((D/r['detail']).read_bytes()).hexdigest()==r['detail_sha256']
print(f'{len(data)} gallery entries checked, with links for {len(urls)} scans.')

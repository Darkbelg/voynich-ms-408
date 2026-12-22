"""Audit the proposal's exact-field claim. Never use these counts as letter counts."""
from pathlib import Path
import csv, hashlib, re
from collections import Counter

here = Path(__file__).resolve().parent
repo = here.parents[2]
for name, folder in [('sources.csv', repo), ('crops.csv', here/'site/dist')]:
    for row in csv.DictReader((here/name).open()):
        assert hashlib.sha256((folder/row['file']).read_bytes()).hexdigest()==row['sha256']
exposures = Counter(r['folio'] for r in csv.DictReader((repo/'multispectral/lazarus.csv').open())
                    if r['group']=='raw' and 'UV' in r['code'])
print('UV codes:', exposures)
targets = ['ypcho','cpheo','saiin','ctheey','ckheey','ypchocpheo','cpheosaiin','ypchocpheosaiin']
for file in ['ZL3b-n.txt','IT2a-n.txt']:
    counts = Counter()
    for line in (repo/'handoff/sources'/file).read_text().splitlines():
        m = re.match(r'^<([^,>]+),[^>]*>\s*(.*)',line)
        if not m or m[1]=='f87r.1':
            continue
        fields = set(re.sub(r'<(?:!.*?|[%$])>','',m[2]).split('.'))
        counts.update(fields.intersection(targets))
    print(file, {k: counts[k] for k in targets})

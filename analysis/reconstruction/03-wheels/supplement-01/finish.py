"""Verify retained evidence and offline links before writing a separate freeze."""
from prepare import *
import re
manifest=work/'manifest.sha256'
assert not manifest.exists()
old=work.parent/'frozen.sha256'
assert hashlib.sha256(old.read_bytes()).hexdigest()=='87d7e2e913652070dbb54346104033b00b31a2db081fab0d6f2d6c728afa6fa4'
originals=old.read_text().splitlines()
for line in originals:
    digest,name=line.split('  ',1)
    assert hashlib.sha256((work.parent/name).read_bytes()).hexdigest()==digest,name
print(len(originals),'parent files unchanged')
files=sorted(p for p in work.rglob('*') if p.is_file() and p.name!='.DS_Store' and '__pycache__' not in p.parts)
links=0
for p in files:
    if p.suffix=='.md':
        for link in re.findall(r'\]\(([^)]+)\)',p.read_text()):
            if link.startswith('https://'):continue
            assert (p.parent/link)==manifest or (p.parent/link).exists(),(p,link)
            links+=1
for row in read('ledger.csv'):
    for k in ('report','records','brief'):assert (work/row[k]).is_file(),row[k]
for row in read('sources.csv'):assert (work/row['local']).is_file()
print(len(files),'supplement files',links,'local links')
manifest.write_text(''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(work)}\n' for p in files))

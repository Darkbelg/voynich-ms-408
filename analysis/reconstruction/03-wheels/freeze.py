from pathlib import Path
from hashlib import sha256
import csv, re
here=Path(__file__).resolve().parent
output=here/'frozen.sha256'
assert not output.exists()
paths=sorted(p for p in here.rglob('*') if p.is_file() and p.name!='.DS_Store' and '__pycache__' not in p.parts)
links=0
for p in paths:
    if p.suffix=='.md':
        for link in re.findall(r'\]\(([^)]+)\)',p.read_text()):
            if link.startswith('https://'):continue
            assert (p.parent/link)==output or (p.parent/link).exists(),(p,link)
            links+=1
with (here/'ledger.csv').open() as f:
    for r in csv.DictReader(f):
        for k in ('brief','report','records'):assert (here/r[k]).is_file()
with (here/'coverage.csv').open() as f:
    for r in csv.DictReader(f):
        if r['status']=='partial':
            assert (here/r['source']).is_file()
            for report in r['reports'].split():assert (here/report).is_file()
print(len(paths),'files',links,'local links')
output.write_text(''.join(f'{sha256(p.read_bytes()).hexdigest()}  {p.relative_to(here)}\n' for p in paths))

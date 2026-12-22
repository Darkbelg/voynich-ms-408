"""One-time release verification and manifest creation, from post-validation only."""
from sources import *
from collections import Counter
import re
freeze=Path('frozen.sha256')
assert not freeze.exists()
ledger=read('ledger.csv')
pairs=read('pairs.csv')
assert {(r['reader'],r['scan'],r['position']) for r in ledger}=={(p['reader'],p[k],str(i+1)) for p in pairs for i,k in enumerate(['first','second'])}
for r in ledger:
    assert r['status']=='filed' and Path(r['notes']).is_file()
assert read('spans.tsv')==[s for r in ledger for s in read(r['raw'])]
assert len(read('coverage.csv'))==4
for r in read('sources.csv'):assert Path(r['local']).is_file()
for r in read('coverage.csv'):
    assert all(Path(r[k].split('#')[0]).exists() for k in ('notes_a','notes_b','map','limits'))
files=sorted(p for p in Path('.').rglob('*') if p.is_file() and p.name!='.DS_Store' and '__pycache__' not in p.parts)
links=0
for p in files:
    assert not p.is_symlink()
    if p.suffix!='.md':continue
    for url in re.findall(r'\]\(([^)]+)\)',p.read_text()):
        if url.startswith('https://'):continue
        path=p.parent/url.split('#')[0]
        assert path==freeze or path.exists(),(p,url)
        links+=1
print(len(files),'files',links,'local links verified')
freeze.write_text(''.join(f'{sha(p)}  {p}\n' for p in files))

"""Freeze this team's files plus the exact local inputs. Run only on development."""
from pathlib import Path
import hashlib, re, os
from prepare import paths, index, windows, read
here=Path.cwd()
items={p for p in Path('.').rglob('*') if p.is_file() and p.name not in {'.DS_Store','frozen.sha256'} and '__pycache__' not in p.parts}
for p in list(items):
    if p.suffix!='.md':continue
    for target in re.findall(r'\]\(([^)]+)\)',p.read_text()):
        if target.startswith('https://'):continue
        q=p.parent/target.split('#')[0]
        if q.name=='frozen.sha256' and q.parent==Path('.'):continue
        assert q.is_file(),(p,q)
        items.add(Path(os.path.relpath(q,here)))
items.update(paths)
for p in paths: items.add(p.parent/'spans.tsv')
for s in {w[0] for w in windows}|{int(r['scan']) for r in read('fresh.csv')}:
    items.add(Path('../../..')/index[s]['file'])
for name in ['../10-checks/READY.md','../10-checks/protocol.md','../03-wheels/gap-audit.tsv','../04-foldouts/gap-context.csv','../06-text/gaps.csv','../01-opening/ledger.csv','../01-opening/report.md','../02-plants/report.md','../05-labels/fields.tsv','../../../AGENTS.md']:
    items.add(Path(name))
for p in ['development.sha256','shortlist.sha256','rule-lock.sha256','protocol.sha256']:
    for line in open(p):
        h,f=line.rstrip().split('  ',1)
        assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==h,f
        items.add(Path(f))
with open('frozen.sha256','w') as f:
    for p in sorted(items):
        assert 'supplement-01' not in str(p)
        print(hashlib.sha256(p.read_bytes()).hexdigest(),p,sep='  ',file=f)
print(len(items),'files with local links resolved and earlier locks intact')

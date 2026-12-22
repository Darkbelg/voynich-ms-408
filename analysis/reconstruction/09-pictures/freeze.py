"""Seal this local development release. Run only on initial publication."""
from source import *
import re,os
assert not Path('frozen.sha256').exists()
external={'../../../index.csv','../coordination/development-v1.sha256','../coordination/development-v1.md','../10-checks/READY.md','../10-checks/protocol.md'}
for l in open('../coordination/development-v1.sha256'):
    external.add('../'+l.strip().split('  ')[1])
for n in sample:external.add(path(n))
for team in ['01-opening','02-plants','03-wheels','04-foldouts','05-labels','06-text']:external.add('../'+team+'/spans.tsv')
for f in Path('.').rglob('*.md'):
    for link in re.findall(r'\]\(([^)]+)\)',f.read_text()):
        if '://' in link:continue
        p=os.path.normpath(f.parent/link.split('#')[0])
        if p!='inputs.sha256':assert Path(p).exists(),(f,p)
        if p.startswith('../'):external.add(p)
for n in sample:
    assert sha(path(n))==idx[n]['sha256']
    for line in Path('report.md').read_text().splitlines():
        if path(n) in line:assert idx[n]['yale_original_url'] in line
for d in ['protocol.sha256','before-read.sha256','blind.sha256']:
    for l in open(d):
        h,p=l.strip().split('  ')
        assert sha(p)==h
with open('inputs.sha256','w') as f:
    for p in sorted(external): print(sha(p),p,sep='  ',file=f)
with open('frozen.sha256','w') as f:
    for p in sorted(Path('.').rglob('*')):
        if p.is_file() and p.name not in ('frozen.sha256','.DS_Store') and '__pycache__' not in p.parts:
            print(sha(p),p,sep='  ',file=f)
print('Offline references and prior seals checked.',len(external),'upstream inputs.')

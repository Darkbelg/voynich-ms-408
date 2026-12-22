"""One offline delivery check. Rebuild the checksum file only after the links resolve."""
import csv
from pathlib import Path
import re
import hashlib
from urllib.parse import unquote
base=Path(__file__).resolve().parent
def check(path):
    assert path.is_file() and path.stat().st_size>0, str(path)
refs=0
for doc in sorted(base.rglob('*.md')):
    for link in re.findall(r'\]\(([^)]+)\)',doc.read_text()):
        if link.startswith(('http://','https://')):
            continue
        dest,_,fragment=link.partition('#')
        path=doc.parent/unquote(dest)
        if path==base/'SHA256SUMS':
            refs+=1
            continue
        if not dest.endswith('/'):
            check(path)
        else:
            assert path.is_dir(),link
        if fragment:
            assert 'id="'+fragment+'"' in path.read_text().lower(),link
        refs+=1
for name in ['windows','details']:
    with (base/(name+'.csv')).open() as f:
        for r in csv.DictReader(f):
            check(base/'windows'/(r['view']+'.png'))
            check(base.parents[2]/r['file_from_project'])
            refs+=2
for name in ['measure','genre','chart','sources','windows','details','observations','verify']:
    check(base/(name+'.py'))
for name,expected in [('design.md','f749946eca1f55ffb6f812f8827d3da48e4c0eae9a3aff12800b8ff91999d4a5'),
                      ('rules.md','61c3e092e647e59896b111c56acb8b318711d3f6f2144d4d176eaccdabca0d33'),
                      ('genre-design.md','d1b784555f053633d1a518d41a73c5f5a96aebc9723b96b12c9366bed1cc4a00'),
                      ('reader/first.md','c2ebd6009389517e00a26ee1cffd5875a6780027291ecfb9bb8ad3cbe983c9cf')]:
    assert hashlib.sha256((base/name).read_bytes()).hexdigest()==expected,name
files=[p for p in sorted(base.rglob('*')) if p.is_file() and p.name not in ('SHA256SUMS','.DS_Store') and '__pycache__' not in p.parts]
with (base/'SHA256SUMS').open('w') as f:
    for path in files:
        print(hashlib.sha256(path.read_bytes()).hexdigest(),path.relative_to(base),sep='  ',file=f)
check(base/'SHA256SUMS')
print(f'{refs} offline references resolved, {len(files)} artifacts fingerprinted. Design, rules, follow-up design and first reading unchanged.')

from pathlib import Path
from hashlib import sha256
import re
def verify(file,folder):
    for line in Path(file).read_text().splitlines():
        h,f=line.split('  ',1)
        assert sha256((Path(folder)/f).read_bytes()).hexdigest()==h,f
verify('2026-12-17.sha256','advance')
verify('before-score.sha256','.')
verify('localization.sha256','.')
entries=sorted(f for f in Path('.').rglob('*') if f.is_file() and f.name not in ['frozen.sha256','.DS_Store'] and '__pycache__' not in f.parts)
with open('frozen.sha256','x') as out:
    for f in entries:print(sha256(f.read_bytes()).hexdigest(),' '+str(f),file=out)
    out.write(Path('inputs.sha256').read_text())
for p in [*Path('.').glob('*.md'),*Path('roles').glob('*.md')]:
    for s in re.findall(r'\]\(([^)]+)\)',p.read_text()):
        assert s.startswith('https:') or (p.parent/s.split('#')[0]).exists(),(p,s)
print('Prior locks and live local links OK')

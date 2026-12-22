"""Check the evidence files and local references without a network connection."""
import csv
from hashlib import sha256
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

D = Path(__file__).resolve().parent
errors = []
files = links = 0


def check(path, expected):
    global files
    files += 1
    try:
        digest = sha256()
        with path.open('rb') as f:
            for chunk in iter(lambda: f.read(1024*1024), b''):
                digest.update(chunk)
        if digest.hexdigest() != expected:
            errors.append(f'Checksum changed: {path}')
    except OSError as exc:
        errors.append(str(exc))


for register in [D/'sources.tsv', *sorted(D.glob('*/sources.tsv'))]:
    with register.open() as f:
        for record in csv.DictReader(f, delimiter='\t'):
            check(register.parent / (record.get('path') or record['local_path']), record['sha256'])
for line in (D/'inputs.sha256').read_text().splitlines():
    digest, path = line.split('  ', 1)
    check(D/path, digest)

for note in [D/'index.html', *D.glob('*.md'), *D.glob('*/*.md')]:
    if note.parent == D/'originals':
        continue
    rule = r'(?:src|href)="([^"]+)"' if note.suffix == '.html' else r'\]\(([^)]+)\)'
    for href in re.findall(rule, note.read_text()):
        parsed = urlsplit(href)
        if parsed.scheme or not parsed.path:
            continue
        links += 1
        if not (note.parent / unquote(parsed.path)).exists():
            errors.append(f'{note} -> {href}')
print(f'{files} checksum comparisons and {links} local paths checked.')
if errors:
    raise SystemExit('\n'.join(errors))

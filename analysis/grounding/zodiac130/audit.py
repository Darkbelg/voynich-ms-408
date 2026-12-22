"""Check source integrity, local links, and the difference from the earlier book."""
import csv, hashlib, json, re, subprocess
from pathlib import Path
from urllib.parse import unquote
here=Path(__file__).resolve().parent
def check_file(path,digest):
    assert hashlib.sha256(path.read_bytes()).hexdigest()==digest,path
def read(path,delimiter='\t'):
    with path.open() as f:return list(csv.DictReader(f,delimiter=delimiter))
for r in read(here/'sources/sources.csv',','):
    check_file(here/'sources'/r['file'],r['sha256'])
for r in read(here.parent/'sources.tsv'):
    if int(r['order']) in [4,130,131,132,133,134]:
        check_file(here.parent/r['file'],r['sha256'])
for md in here.glob('*.md'):
    for path in re.findall(r'\]\(([^)]+)\)',md.read_text()):
        if path.startswith('http'):continue
        assert (here/unquote(path.split('#')[0])).exists(),path
for url in re.findall(r'(?:href|src)="([^"]+)"',(here/'index.html').read_text()):
    if not url.startswith('http'):assert (here/url.split('#')[0]).exists(),url
for n in [10,11]:
    assert f'id="f{70 if n==10 else 71}v' in (here/f'sources/q{n}.html').read_text().lower()
book=json.loads((here/'../../parallel/book.js').read_text().removeprefix('const book=').rstrip(';\n'))
p=book['pages'][129]
assert p['localGroups'].pop('130099006')=='Group 57'
assert '130070006' in p['inkNotes'].pop('130099006')
old='const book='+json.dumps(book,ensure_ascii=False,separators=(',',':'))+';\n'
assert hashlib.sha256(old.encode()).hexdigest()==(here/'original.sha256').read_text().split()[0]
before=read(here/'before.tsv')
after=read(here/'runs.tsv')
assert len(before)==len(after)
assert [(a['word'],a['tokens'],b['tokens']) for a,b in zip(before,after) if a!=b]==[('13009902','●◈✚','✦◈✚')]
for fn in ['unchanged.sha256','crops.sha256']:
    subprocess.run(['sha256sum','-c','--quiet',fn],cwd=here,check=True)
print('Verified the archived sources, links, photographs and single book change.')

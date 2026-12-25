"""Verify the comparison ledger, source files, page and local references offline."""
from pathlib import Path
import csv, hashlib, re
from urllib.parse import unquote
from PIL import Image
root=Path(__file__).parent
n=0
seen=set()
errors=[]
for ledger in root.rglob('sources.tsv'):
    if 'originals' in ledger.parts:continue
    for r in csv.DictReader(ledger.open(),delimiter='\t'):
        name=next(iter(r.values()))
        if not name and not r['sha256'] and r.get('version or extent')=='connection timed out':
            print('Logged access failure',r['url'])
            continue
        file=(ledger.parent/name).resolve()
        sha=r['sha256']
        if not file.is_file() or hashlib.sha256(file.read_bytes()).hexdigest()!=sha:
            errors.append((ledger.name,str(file),sha[:10]))
        seen.add(file)
        n+=1
print(n,'ledger records,',len(seen),'distinct files')
for doc in list(root.glob('*/README.md'))+[root/'README.md',root/'index.html',root/'plan.md']:
    if not doc.exists():
        errors.append(str(doc))
        continue
    for url in re.findall(r'(?:\]\(|(?:href|src)=")([^"\)\s]+)',doc.read_text()):
        if url.startswith(('https:','http:','#','data:')):continue
        ref=(doc.parent/unquote(url.split('#')[0])).resolve()
        if not ref.exists(): errors.append((doc.parent.name,url))
for r in csv.DictReader((root/'excerpts.tsv').open(),delimiter='\t'):
    with Image.open(root/r['detail']) as im:
        assert im.size==(int(r['width']),int(r['height']))
        im.verify()
    with Image.open(root/r['source']) as orig:
        assert int(r['x'])+int(r['width'])<=orig.width
        assert int(r['y'])+int(r['height'])<=orig.height
for file in sorted(root.glob('**/originals/**/*')):
    if file.is_file() and file.resolve() not in seen:
        print('check source',file.relative_to(root))
for issue in errors:print('check reference',issue)
assert not errors
print('Sources, local references and excerpt sizes verified.')

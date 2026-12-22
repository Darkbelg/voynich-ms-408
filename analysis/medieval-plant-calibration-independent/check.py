from pathlib import Path
import csv,hashlib,re
from urllib.parse import unquote
from PIL import Image
sources=list(csv.DictReader(open('sources.csv')))
for x in sources:
    assert hashlib.sha256(Path(x['path']).read_bytes()).hexdigest()==x['sha256'],x['path']
assert len(list(Path('originals').glob('*.jpg')))==453
for path in Path('originals').glob('*.jpg'):
    with Image.open(path) as a:a.verify()
for doc in ['README.md','methods.md','index.html']:
    body=Path(doc).read_text()
    for link in re.findall(r'(?:href="|src="|\]\()([^"\)]+)',body):
        if link.startswith('https://'):continue
        p,_,tag=unquote(link).partition('#')
        dest=Path(p or doc)
        assert dest.exists(),(doc,link)
        if tag and dest.suffix=='.html':assert f'id="{tag}"' in dest.read_text(),link
assert len(list(csv.DictReader(open('results.csv'))))==50
print(len(sources),'source hashes, 453 JPEGs, report and gallery local links, 50 result rows OK')

from compare import *
from pathlib import Path
import json,hashlib
def digest(file):
    return hashlib.sha256(Path(file).read_bytes()).hexdigest()
data=json.loads(Path('entries.json').read_text())
shared=defaultdict(list)
for r in read('shared-prose.csv'):shared[r['source'],r['target']].append(r)
for d in data:
    d['phrases']=shared[d['source']['folio'],d['target']['folio']]
src=Path('template.html').read_text()
assert src.count('/*RECORDS*/')==1
Path('index.html').write_text(src.replace('/*RECORDS*/',json.dumps(data,ensure_ascii=False).replace('</','<\\/')))
sources=[]
def add(f,u,a,when,v,sha=None):
    if sha:assert digest(f)==sha,f
    sources.append(dict(file=f,url=u,author=a,retrieved=when,version=v,sha256=sha or digest(f)))
used={i['scan'] for name in ('herbal.csv','fragment.csv') for i in read(name)}
for i in read('../../index.csv'):
    if i['order'] in used:
        add('../../'+i['file'],i['yale_original_url'],'Yale University Library, Beinecke MS 408','unknown, held locally 2026-12-17','image '+i['image_id'],i['sha256'])
for r in read('../decipherment-review/sources.csv')[:2]:
    add(r['path'],r['url'],r['author_institution'],'unknown, accessed '+r['local_access_existing_copy'],r['version'],r['sha256'])
for name in ('Plant matches.csv','Historical plant matches.csv','analysis/details.txt','analysis/build.py','index.csv'):
    add('../../'+name,'','Local project','accessed 2026-12-17','existing project file')
for r in read('../bouchard-overlap/sources.csv'):
    if r['local_path'].endswith(('2026-11-18-dam-en-fin-de-ligne/RAPPORT.md','2026-11-18-renvois-entre-plantes/RAPPORT.md')):
        add('../bouchard-overlap/'+r['local_path'],r['original_url'],r['publisher'],r['retrieval_date'],r['commit'],r['sha256'])
print(len(sources),'sources')
save('sources.csv',sources)

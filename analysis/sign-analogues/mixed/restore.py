"""Restore the Museo Galileo scans and transcriptions in the earlier source lists."""
from pathlib import Path
import tempfile,hashlib,subprocess,csv,concurrent.futures
base=Path(__file__).resolve().parents[2]
def fetch(item):
    path,(url,h)=item
    assert path.is_relative_to(base) and url.startswith('https://brunelleschi.imss.fi.it/michaelofrhodes/')
    if path.exists():
        assert hashlib.sha256(path.read_bytes()).hexdigest()==h
        return
    path.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=path.parent) as tmp:
        a=Path(tmp)/path.name
        proc=subprocess.run(['curl','-fsSL','--connect-timeout','6','--max-time','20','--retry','1','-o',a,url])
        if proc.returncode or hashlib.sha256(a.read_bytes()).hexdigest()!=h:
            print('not restored',path.name,proc.returncode,flush=True)
            return
        a.rename(path)
jobs={}
for name in ['route-hands/pages.csv','route-hands/voyages.csv','foldout-corner/venetian/sources.csv']:
    file=base/name
    for row in csv.DictReader(file.open()):
        url=row.get('original') or row['original_url']
        p=(file.parent/(row.get('local') or row['local_path'])).resolve()
        sha=row.get('sha256_or_error') or row['sha256']
        if 'michaelofrhodes/' in url and len(sha)==64 and (p.parent.name=='images' or p.name.startswith('page_') or p.name.startswith('life_writing') or p.name=='index-online.html'):
            jobs[p]=(url,sha)
def first(item):
    return not any(x in item[0].name for x in ('010a','life_writing','_92a','_10a','012a','_12a'))
with concurrent.futures.ThreadPoolExecutor(5) as pool:
    list(pool.map(fetch,sorted(jobs.items(),key=first)))
print(sum(p.is_file() for p in jobs),'of',len(jobs),'verified')

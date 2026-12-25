"""Restore missing, previously archived comparison originals. Never replace a different file."""
from pathlib import Path
import csv, subprocess, tempfile, hashlib, concurrent.futures
root=Path(__file__).resolve().parents[3]
g=root/'analysis/medieval-reference/cases/german'
c=root/'analysis/cappelli'
jobs=[]
for r in csv.DictReader(open(root/'index.csv')):
    if int(r['order']) in [119,176]:jobs.append((root/r['file'],r['yale_original_url'],r['sha256']))
r=next(csv.DictReader(open(c/'sources.csv')))
jobs.append((c/r['local_path'],r['original_url'],r['sha256']))
for r in csv.DictReader(open(g/'sources.tsv'),delimiter='\t'):
    if '/cpg5/4/' in r['url'] or r['path'] in ['originals/manifest.json','originals/zimmermann010.jpg']:
        jobs.append((g/r['path'],r['url'],r['sha256']))
def get(job):
    path,url,sha=job
    assert path.is_relative_to(root) and url.startswith(('https://collections.library.yale.edu/download/tiff/', 'https://archive.org/download/lexiconabbreviat29capp/', 'https://digi.ub.uni-heidelberg.de/diglit'))
    if path.exists():return hashlib.sha256(path.read_bytes()).hexdigest()==sha
    path.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=path.parent) as tmp:
        a=Path(tmp)/path.name
        proc=subprocess.run(['curl','-fsSL','--connect-timeout','9','--max-time','95','--retry','1','-o',a,url])
        if proc.returncode or hashlib.sha256(a.read_bytes()).hexdigest()!=sha:
            print('not restored',path.name,proc.returncode,flush=True)
            return False
        a.rename(path)
        return True
with concurrent.futures.ThreadPoolExecutor(5) as pool:
    print(sum(pool.map(get,sorted(jobs,key=lambda t:t[0].name not in ['17r.jpg','zimmermann010.jpg'] ))),'verified of',len(jobs))

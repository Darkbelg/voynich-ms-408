"""Re-use originals, URLs, versions and dates. Verify local bytes against earlier ledgers."""
from pathlib import Path
import csv,os,hashlib
h=Path(__file__).resolve().parent
a=h.parent
plan=a/'rescan/distinct/retry/prior-work/plan'
def read(p):
    with p.open() as f: yield from csv.DictReader(f,delimiter=',' if p.suffix=='.csv' else '\t')
def digest(p):
    with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def source(p,url,author,date,version,sha,location):
    assert digest(p)==sha,p
    out.writerow([os.path.relpath(p,h),url,author,date,version,sha,'2026-12-25',location])
with (h/'sources.tsv').open('w') as f:
    out=csv.writer(f,delimiter='\t',lineterminator='\n')
    out.writerow('path url author retrieved version sha256 verified locator'.split())
    scans={int(r['scan']) for r in read(plan/'sites.tsv')}|{79,201,183,184,202}
    if (h/'5/photographs.txt').exists(): scans.update(map(int,(h/'5/photographs.txt').read_text().split()))
    for r in read(h.parents[1]/'index.csv'):
        if int(r['order']) in scans:
            source(h.parents[1]/r['file'],r['yale_original_url'],'Yale University Library, Beinecke MS 408','2026-12-18','ordinary colour TIFF '+r['image_id'],r['sha256'],r['yale_label']+' see sites.tsv, 2/scores.tsv and stage reports')
    for ledger in (plan/'sources.tsv',plan/'castilian/sources.tsv',a/'reference-plan/tenth/prior/archive/sources.tsv'):
        for r in read(ledger):
            if not r['local_path'].endswith(('text-gor.htm','ReF-v1.0.2.tar.gz','source.tar.gz','ingredients.pdf')):continue
            source((ledger.parent/r['local_path']).resolve(),r['original_url'],r.get('author_institution',r.get('publisher')),r.get('retrieved') or r['retrieval_date'],r.get('version') or r['commit'],r['sha256'],'See 3/truth.tsv, 3/curator.md, 2/independent.md, prior plan p. 83')

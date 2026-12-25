"""Restore only missing ordinary Yale files for the selected folios, checking the book ledger."""
from pathlib import Path
import csv, subprocess, hashlib, concurrent.futures, tempfile
root=Path(__file__).resolve().parents[4]
def get(r):
    path=root/r['file']
    if path.exists():
        assert hashlib.file_digest(path.open('rb'),'sha256').hexdigest()==r['sha256']
        return
    url=r['yale_original_url']
    assert url=='https://collections.library.yale.edu/download/tiff/'+r['image_id']
    assert path.parent==root/'images' and path.suffix=='.tif'
    with tempfile.TemporaryDirectory(dir=root/'images') as d:
        src=Path(d)/'source.tif'
        subprocess.run(['curl','-fsSL','--retry','2','--max-time','90','-o',src,url],check=True)
        assert hashlib.file_digest(src.open('rb'),'sha256').hexdigest()==r['sha256']
        if not path.exists():
            src.rename(path)
        print(r['order'], 'verified',flush=True)
rows={r['order']:r for r in csv.DictReader(open(root/'index.csv'))}
ids=[r['scan'] for r in csv.DictReader(open(root/'analysis/parallel/folios.csv')) if '4' in r['folio']]
with concurrent.futures.ThreadPoolExecutor(4) as pool:
    list(pool.map(get,[rows[i] for i in [*ids,'7','11','64']]))

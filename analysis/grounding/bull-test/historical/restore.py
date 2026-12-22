"""Restore missing photographs in the earlier verified source register, never overwrite a local copy."""
import csv, subprocess, hashlib, concurrent.futures, datetime, os
from pathlib import Path
here=Path(__file__).resolve().parent
sky=here.parents[2]/'sky/aldebaran-medieval'
tasks=[]
for base in [sky,sky/'calendar',sky/'instruments']:
    with (base/('register.csv' if base.name=='instruments' else 'sources.csv')).open() as f:
        for record in csv.DictReader(f):
            if 'path' in record:record['local_path']=record.pop('path');record['original_url']=record.pop('url')
            file=record['local_path']
            if file.startswith('originals/harley/') or file in ('originals/harley.html','originals/harley-text.html','originals/iudicia.html','originals/VII.pdf','originals/skeat.pdf','originals/skeat-ocr.txt'):
                tasks.append((base/file,record))
def get(pair):
    target,rec=pair
    rec=dict(rec)
    if 'author_institution' in rec:
        rec['author_or_institution']=rec.pop('author_institution')
        rec['retrieval_date']=rec.pop('retrieved')
    status='existing'
    url=rec['original_url']
    if not target.is_file():
        dl=subprocess.run(['curl','-fsSL','--retry','1','--max-time','35',url],capture_output=True)
        if dl.returncode:
            print('Missing',target.name,dl.stderr.decode()[:110],flush=True)
            return None
        if hashlib.sha256(dl.stdout).hexdigest()!=rec['sha256']:
            print('Historical checksum mismatch',target.name,flush=True)
            return None
        target.write_bytes(dl.stdout)
        status='restored'
    assert hashlib.sha256(target.read_bytes()).hexdigest()==rec['sha256']
    return {**rec,'local_path':os.path.relpath(target,here),'check':'SHA-256 matches','checked_on':str(datetime.date.today()),'restored_2026_12_20':'yes' if target.suffix in ('.jpg','.pdf') else 'no'}
if __name__=='__main__':
    with concurrent.futures.ThreadPoolExecutor(3) as pool:
        found=[f for f in pool.map(get,sorted(tasks,key=lambda x: x[0].name not in ('11r.jpg','1v.jpg','VII.pdf'))) if f]
    with (here/'sources.csv').open('w') as f:
        out=csv.DictWriter(f,fieldnames=found[0].keys());out.writeheader();out.writerows(found)
    print('Verified',len(found),'of',len(tasks))
    if len(found)!=len(tasks):raise SystemExit(1)

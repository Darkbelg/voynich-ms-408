"""Restore missing originals without overwriting uploads. Verify against the Yale index."""
import concurrent.futures, csv, datetime, hashlib, os, subprocess, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]

def valid(path, r):
    if not path.exists() or path.stat().st_size != int(r['bytes']):
        return False
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest() == r['sha256']

def fetch(r):
    path = ROOT/r['file']
    if path.exists():
        return 'existing' if valid(path,r) else 'incomplete upload'
    with tempfile.NamedTemporaryFile(dir=path.parent) as tmp:
        result = subprocess.run(['curl','-fsSL','--max-time','180','--retry','2','--retry-delay','3',r['yale_original_url'],'-o',tmp.name])
        if result.returncode or not valid(Path(tmp.name), r):
            return 'download failed verification'
        os.chmod(tmp.name,0o644)
        try:
            os.link(tmp.name, path)
        except FileExistsError:
            return 'existing' if valid(path,r) else 'incomplete upload'
    return 'downloaded'

if __name__ == '__main__':
    scans=list(csv.DictReader((ROOT/'index.csv').open()))
    register=HERE/'sources.csv'
    prior={r['order']:r for r in csv.DictReader(register.open())} if register.exists() else {}
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        for fut,r in [(f,r) for f,r in zip([pool.submit(fetch,r) for r in scans],scans)]:
            status=fut.result()
            print(r['order'],status,flush=True)
            now=datetime.date.today().isoformat()
            if r['order'] not in prior or status!='existing':
                prior[r['order']]=dict(r,institution='Yale University Library Beinecke MS 408',status=status,
                                      retrieved=now if status=='downloaded' else '',checked=now)
            tmp=register.with_suffix('.tmp')
            with tmp.open('w') as f:
                out=csv.DictWriter(f, fieldnames=[*r,'institution','status','retrieved','checked'])
                out.writeheader()
                out.writerows(prior[n] for n in sorted(prior,key=int))
            tmp.replace(register)

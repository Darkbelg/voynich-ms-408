"""Historical recovery script for the retired archive-01 release."""
if __name__ == "__main__":
    raise SystemExit("The release has been retired. Use python3 restore.py --all at repository root.")
from fetch import *
import shutil

def restore(item):
    archive,missing=item
    with tempfile.TemporaryDirectory(dir=ROOT/'images') as d:
        path=Path(d)/archive
        print(archive,len(missing),flush=True)
        subprocess.run(['gh','release','download','archive-01','-R','Darkbelg/voynich-ms-408','--pattern',archive,'--dir',d],check=True)
        with path.open('rb') as f:
            if hashlib.file_digest(f,'sha256').hexdigest()!=hashes[archive]:
                raise ValueError(archive)
        subprocess.run(['tar','--zstd','-xf',path,'-C',d,'--',*missing],check=True)
        for file in missing:
            if not valid(Path(d)/file,scans[file]):
                raise ValueError(file)
            if not (ROOT/file).exists():
                os.link(Path(d)/file,ROOT/file)
        print('restored',archive,flush=True)
        return item

if __name__=='__main__':
    hashes={a:b for b,a in (line.split() for line in (ROOT/'SHA256SUMS').read_text().splitlines())}
    src=HERE/'sources.csv'
    scans={r['file']:r for r in csv.DictReader(src.open())}
    jobs={}
    for r in csv.DictReader((ROOT/'archive-index.tsv').open(),delimiter='\t'):
        if r['path'] in scans and not (ROOT/r['path']).exists():
            jobs.setdefault(r['archive'],[]).append(r['path'])
    with concurrent.futures.ThreadPoolExecutor(3) as pool:
        for fut in concurrent.futures.as_completed([pool.submit(restore,j) for j in jobs.items()]):
            try:
                archive,files=fut.result()
            except Exception as e:
                print(e,flush=True)
                continue
            for file in files:
                scans[file].update(status='archive-01 '+archive,retrieved=datetime.date.today().isoformat())
            tmp=src.with_suffix('.tmp')
            with tmp.open('w') as f:
                out=csv.DictWriter(f, fieldnames=list(next(iter(scans.values()))))
                out.writeheader();out.writerows(scans.values())
            tmp.replace(src)

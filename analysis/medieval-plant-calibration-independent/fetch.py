from pathlib import Path
import hashlib,csv,subprocess,concurrent.futures
base=Path('../bouchard-overlap/originals/research/2026-12-14-manuscrits-apparentes/catalogues')
hashes={r['item']:r['sha256'] for r in csv.DictReader(open(base/'hash-external.csv'))}
def get(r):
    p=Path('originals')/r['url'].split('/')[-1]
    if not p.exists():
        subprocess.run(['curl','-fsSL','--retry','2','--max-time','40',r['url'],'-o',str(p)])
    if not p.exists() or hashes.get(r['item'])!=hashlib.sha256(p.read_bytes()).hexdigest():
        print(r['item'],p,hashes.get(r['item']),flush=True)
rows=[r for r in csv.DictReader(open(base/'external.csv')) if r['book']=='m652']
with concurrent.futures.ThreadPoolExecutor(5) as pool:list(pool.map(get,rows))

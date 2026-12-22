from pathlib import Path
import csv,hashlib,subprocess,concurrent.futures
base=Path('../../bouchard-overlap/originals/research/2026-12-14-manuscrits-apparentes/catalogues')
hashes={r['item']:r['sha256'] for r in csv.DictReader(open(base/'hash-external.csv'))}
def fetch(row):
    book,item,loc,url,sha=row
    if not url:return [*row,'','','missing in source index']
    p=Path('originals')/url.split('/')[-1]
    if book=='m652':p=Path('../../medieval-plant-calibration-independent/originals')/p.name
    if not p.exists() and book!='m652':
        subprocess.run(['curl','-fsSL','--retry','2','--max-time','40',url,'-o',str(p)])
    digest=hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else ''
    return [*row,str(p),digest,'ok' if digest and digest==sha else 'check']
rows=[(r['book'],r['item'],r['label']+r['part'],r['url'],hashes.get(r['item'],'')) for r in csv.DictReader(open(base/'external.csv')) if r['book'] in ('jac','nap','m652')]
with open('purdue.csv','w') as f,concurrent.futures.ThreadPoolExecutor(5) as pool:
    out=csv.writer(f)
    out.writerow('book item location url reference_sha256 file sha256 status'.split())
    for r in pool.map(fetch,rows):
        out.writerow(r)
        if r[-1]=='check':print(r,flush=True)

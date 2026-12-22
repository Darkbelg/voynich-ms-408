import csv,subprocess,hashlib
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
rows=list(csv.DictReader(open(next(Path('../../bouchard-overlap/originals/research').glob('*astres-et-humeurs/comparaisons.csv')))))
def get(row):
    name=row['copy']+row['folio']
    if name not in ['M85r','M85v','M86r','H43v','P59r']:return
    p=Path('originals/'+name+'.jpg')
    if not p.exists():subprocess.run(['curl','-fsSL',row['scan'],'-o',str(p)])
    print(name,p.exists() and hashlib.sha256(p.read_bytes()).hexdigest()==row['sha256'])
with ThreadPoolExecutor(5) as pool:list(pool.map(get,rows))

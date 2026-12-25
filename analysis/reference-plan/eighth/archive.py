from pathlib import Path
import tarfile, hashlib, csv
d=Path(__file__).resolve().parent
src=d/'../../bouchard-overlap'
r=next(csv.DictReader(open(src/'sources.csv')))
dest=d/'prior'
dest.mkdir(exist_ok=True)
with (d/'external.tsv').open('w') as f, tarfile.open(src/'source.tar.gz','r|gz') as arc:
 t=csv.DictWriter(f,fieldnames='path original_url author retrieved commit sha256'.split(),delimiter='\t',lineterminator='\n');t.writeheader()
 for m in arc:
    k=m.name.partition('/')[2]
    if k not in ['research/2026-12-15-lettres-abregees/EXCEPTIONS.md','research/2026-11-18-racines-fourchues/RAPPORT.md','research/2026-11-18-racines-fourchues/PROTOCOLE.md']:continue
    data=arc.extractfile(m).read()
    loc=dest/Path(k).name
    loc.write_bytes(data)
    t.writerow(dict(path=str(loc.relative_to(d)),original_url='https://github.com/alxbouchard/voynich-research/blob/'+r['commit']+'/'+k,author=r['publisher'],retrieved=r['retrieval_date'],commit=r['commit'],sha256=hashlib.sha256(data).hexdigest()))

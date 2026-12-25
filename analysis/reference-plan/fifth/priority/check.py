"""Find prior language about the four inner inscriptions in archived Bouchard texts."""
from pathlib import Path
import csv,tarfile,re,hashlib
d=Path(__file__).resolve().parent
b=d.parents[2]/'bouchard-overlap'
with (b/'sources.csv').open() as f:r=next(csv.DictReader(f))
p=b/'source.tar.gz'
assert r['local_path']==p.name
with p.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==r['sha256']
match=re.compile(r'(?i)68v|1240(?:32|36|40|44)00[1-8]')
order=re.compile(r'(?i)0[,; –/→.-]+1[,; –/→.-]+2[,; –/→.-]+3|z[eé]ro.{0,32}(?:trois|deux)|clockwise|sens horaire|[ée]toiles? (?:isol[ée]e|seule)|rayons?|gallows|potence|croissants?')
rows=[]
total=0
with tarfile.open(p,'r|gz') as f:
 for m in f:
    if not m.isfile() or not m.name.lower().endswith(('.md','.txt','.rst','.html','.tex','.org')):continue
    data=f.extractfile(m).read().decode('utf-8','replace')
    total+=1
    if not match.search(data):continue
    path=m.name.split('/',1)[1]
    near=[i for i,line in enumerate(data.splitlines(),1) if match.search(line)]
    around=sorted({n for i in near for n in range(i-6,i+7)})
    other=[i for i,line in enumerate(data.splitlines(),1) if i in set(around) and order.search(line)]
    rows.append([path,len(near),' '.join(map(str,near[:10])),len(other),' '.join(map(str,other[:10]))])
with (d/'archive.tsv').open('w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 w.writerow('file references first_lines nearby_terms first_term_lines'.split());w.writerows(rows)
print(total,len(rows),sum(bool(row[3]) for row in rows))

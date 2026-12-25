"""Find mentions of the proposed comparisons in the annotated Bouchard archive."""
from pathlib import Path
import csv,tarfile,re,hashlib
d=Path(__file__).resolve().parent
b=d.parents[1]/'bouchard-overlap'
with (b/'sources.csv').open() as f:r=next(csv.DictReader(f))
p=b/'source.tar.gz'
with p.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==r['sha256']
match=re.compile(r'(?i)\b(si[nſ]{1,2}en|krefte[n̄]?|nimm?er)\b|\b(F067|F091|F024)\b|[ſs]inn?ē|1930310(28|35)|1940310(28|36)|193029037|138013012|150111001|150112001')
around=re.compile(r'(?i)(conjonction|conjunction|coordination|connecteur|connector|insertion|intercal[ée])')
cup=re.compile(r'(?i)doublement|g[ée]mination|geminat|doubl(é|ing)|cup count|croissants?')
rows=[]
total=0
with tarfile.open(p,'r|gz') as f:
 for m in f:
    if not m.isfile() or not m.name.lower().endswith(('.md','.txt','.rst','.html','.tex','.org')):continue
    data=f.extractfile(m).read().decode('utf-8','replace')
    total+=1
    if not match.search(data) and not(around.search(data) and cup.search(data)):continue
    path=m.name.split('/',1)[1]
    inds=lambda pat:' '.join(str(i) for i,line in enumerate(data.splitlines(),1) if pat.search(line))[:200]
    rows.append([path,inds(match),inds(around),inds(cup)])
with (d/'prior.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow('file main insertion doubled'.split());w.writerows(rows)
print(total,len(rows))

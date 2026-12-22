"""Reproduce the historical source checks, PDF views and Lylye comparison offline."""
import csv
import hashlib
from pathlib import Path
import re
import subprocess
from collections import defaultdict, Counter

here = Path(__file__).resolve().parent
items = [
    ('../../recipe-parallels/german', 2, [('DSA',98),('Arstedie',211)]),
    ('../../reproductive-tests/05-recipes', 377, [('Trotula',119)]),
    ('../../recipe-parallels/targeted', 6, []),
    ('../../recipe-parallels/english', 7, [('Lylye',83)]),
    ('../../recipe-parallels/english', 6, []),
]
with (here/'sources.tsv').open('w') as f:
    out=csv.writer(f, delimiter='\t', lineterminator='\n')
    out.writerow(['path','original_url','creator','version','retrieved','sha256','ledger','line','views_pdf_page'])
    for folder, line, views in items:
        sep=',' if folder.endswith('05-recipes') else '\t'
        ledger=folder+'/sources.'+('csv' if sep==',' else 'tsv')
        row=next(csv.reader([(here/ledger).read_text().split('\n')[line-1]],delimiter=sep))
        path,url,author,version,date,digest=row[:6]
        if folder.endswith(('german','english')): date,version=version,date
        path=(here/folder/path).resolve()
        assert hashlib.sha256(path.read_bytes()).hexdigest()==digest
        out.writerow(['../../'+str(path.relative_to(here.parents[1])),url,author,version,date,digest,ledger,line,', '.join(k+'.png '+str(n) for k,n in views)])
        for k,n in views:
            subprocess.run(['pdftoppm','-singlefile','-scale-to','1300','-png','-f',str(n),'-l',str(n),str(path),str(here/k)],check=True)
d=defaultdict(list)
with (here/'../../recipe-parallels/english/entries.tsv').open() as f:
    for i,r in enumerate(csv.DictReader(f,delimiter='\t'),2):
        terms=re.findall(r'\b(mente|absinthium|capilli veneris)\b', r['ingredient'])
        d[r['chapter_id']].extend((i,t,r['ingredient'],r['pdf_page'],r['row_excluding_headings']) for t in terms)
stats=Counter()
with (here/'pairs.tsv').open('w') as f:
    out=csv.writer(f,delimiter='\t',lineterminator='\n')
    out.writerow(['chapter_id','ingredient','group','entries_line','pdf_page','row'])
    for cid,rows in d.items():
        terms={r[1] for r in rows}
        if len(terms)<2:continue
        for i,t,name,p,n in rows: out.writerow([cid,name,t,i,p,n])
        stats[tuple(sorted(terms))]+=1
        if terms=={'mente','absinthium'} and rows[-1][0]==rows[0][0]+1:
            stats['consecutive '+rows[0][1]+' first']+=1
print(len(d),'IDs',stats)

"""Append individual hand readings with their original references."""
import csv,sys,re
from pathlib import Path
name=sys.argv[1]
assert re.fullmatch(r'(0[1-9]|10)[ab]',name)
rows=list(csv.DictReader(open('packets/'+name[:2]+'.tsv'),delimiter='\t'))
path=Path('readers/'+name+'.tsv')
existing=list(csv.DictReader(path.open(),delimiter='\t')) if path.exists() else []
for row,old in zip(rows,existing,strict=False):
    assert all(row[k]==old[k] for k in row) and old['vote'] in set('CEMUX') and old['note'].strip()
batch=[]
for line in sys.stdin:
    if not line.strip():continue
    s,v,n=line.strip().split(maxsplit=2)
    item=rows[len(existing)+len(batch)]
    assert int(s)==int(item['serial']) and v in set('CEMUX') and '\t' not in n,(line,item['serial'])
    batch.append(dict(**item,vote=v,note=n))
if batch:
    with path.open('a') as f:
        out=csv.DictWriter(f,fieldnames=batch[0].keys(),delimiter='\t',lineterminator='\n')
        if not existing:out.writeheader()
        out.writerows(batch)
print(name,len(existing)+len(batch),'of',len(rows))

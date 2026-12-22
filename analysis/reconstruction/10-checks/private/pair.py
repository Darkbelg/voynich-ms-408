"""Pair only by preassigned field. No matching or merging of forms."""
import csv
from pathlib import Path
import hashlib

def table(name,sep='\t'):
    with open(name,newline='') as f:
        rows=list(csv.DictReader(f,delimiter=sep))
    assert all(None not in row and all(v.strip() for v in row.values()) for row in rows),name
    return rows

fields=table('sources.csv',',')
ids=[r['id'] for r in fields]
assert len(ids)==len(set(ids))==30
readers={}
for who in ('04','05'):
    name='packet/'+who+'.tsv'
    assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==Path(who+'.sha256').read_text().split()[0]
    rows=table(name)
    assert [r['id'] for r in rows]==ids
    readers[who]={r['id']:r for r in rows}
assert list(readers['04'][ids[0]])==list(readers['05'][ids[0]])
cols=list(readers['04'][ids[0]])[1:]
with open('paired.tsv','w',newline='') as out:
    w=csv.writer(out,delimiter='\t',lineterminator='\n')
    w.writerow(['id','scan','folio','plate','context','from_x','to_x','near_y']+
               [who+'_'+c for who in readers for c in cols])
    for f in fields:
        key=f['id']
        plate='packet/'+key+'.png'
        context='packet/'+key[:3]+'-context.png'
        assert all(Path(file).is_file() for file in (plate,context,f['local_from_private']))
        w.writerow([key,f['scan'],f['folio'],plate,context,f['target_left'],f['target_right'],f['approx_y']]+
                   [reader[key][c] for reader in readers.values() for c in cols])
print('Paired',len(ids),'windows on',len({r['scan'] for r in fields}),'scans, in common final table order.')

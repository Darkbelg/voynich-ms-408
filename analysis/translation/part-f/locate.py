import csv, subprocess, hashlib
from pathlib import Path
here=Path(__file__).parent.resolve()
root=here.parents[2]
def read(p, d=','):
    with open(p) as f:return list(csv.DictReader(f,delimiter=d))
def save(p, rows):
    with open(here/p,'w') as f:
        writer=csv.DictWriter(f, fieldnames=rows[0],delimiter='\t',lineterminator='\n')
        writer.writeheader(); writer.writerows(rows)
F=[]
for r in read(here.parent/'labels/register.tsv','\t'):
    if r['id'].startswith('F') and 178<=int(r['scan'])<=182:
        F.append({k:r[k] for k in ['id','scan','box']})
save('boxes.tsv',F)
index={r['order']:r for r in read(root/'index.csv')}
files=[]
for r in read(root/'analysis/dictionary/10-review/corpus/sources.csv'):
    if r['order'] in {f['scan'] for f in F}:
        assert index[r['order']].items()<=r.items()
        with open(root/r['file'],'rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==r['sha256']
        files.append(dict(r,file='../../../'+r['file']))
        subprocess.run(['vipsthumbnail',str(root/r['file']),'--size','1900x1700','-o',str(here/(r['order']+'.jpg'))+'[Q=95]'],check=True)
save('source.tsv',files)

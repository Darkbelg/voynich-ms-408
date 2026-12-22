"""Reconcile export with the visual gallery, write coordinate-only reader aids."""
from pathlib import Path
import csv, json, os, hashlib
HERE=Path(__file__).resolve().parent
os.chdir(HERE)
def read(file,sep='\t'):
    with open(file) as s:return list(csv.DictReader(s,delimiter=sep))
def save(p,rows):
    with open(p,'w') as f:
        out=csv.DictWriter(f,fieldnames=rows[0],delimiter='\t',lineterminator='\n')
        out.writeheader();out.writerows(rows)
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
original='originals/root-comparisons.tsv'
data=read(original)
v=json.loads(Path('../atlas.js').read_text()[12:].strip(' ;\n'))
p=json.loads(Path('../top-five.js').read_text().split('=',1)[1].strip(' ;\n'))
saves={}; selected=[];targets=[]
for item in data:
    key=item['link'].split('#')[1]
    i,h,*rest=key.split('/')
    a,b=v['entries'][i],v['entries'][h]
    assert (i,h)==(item['drawing'],item['plant'])
    assert a['box']==list(map(int,item['box'].split(','))) and b['box']==list(map(int,item['plant_box'].split(',')))
    assert (a['folio'],b['folio'])==(item['folio'],item['plant_folio'])
    parts=[t for t,meta in p[i].items() if any(r['id']==h for r in meta['items'])]
    part=rest[1] if len(rest)>1 else parts[0]
    assert part in parts
    saves[key]={'state':item['judgment'],'note':item['note']}
    selected.append(dict(key=key,drawing=i,scan=a['n'],plant=h,target=b['n'],part=part,other_parts=' '.join(t for t in parts if t!=part),state=item['judgment']))
    targets.append(dict(drawing=i,scan=a['n'],folio=a['folio'],box=item['box']))
assert len(saves)==len(data)==11
save('pairs.tsv',selected);save('records/targets.tsv',targets)
# The browser owns this file after the initial snapshot. Never overwrite it on rerun.
initial=json.dumps(saves,ensure_ascii=False,indent=2)+'\n'
Path('originals/export.json').write_text(initial)
if __name__=='__main__' and not Path('../saved-matches.json').exists():
    with open('../saved-matches.json','x') as out:out.write(initial)
for n in set(r['scan'] for r in targets)|{167}:
    src=Path(f'../../parallel/data/{n:03}.js').read_text()
    marks=json.loads(src.split(',',1)[1].split(');')[0])
    save(f'records/boxes-{n}.tsv',[dict(ink=m[0],left=m[5],top=m[6],right=m[7],bottom=m[8]) for m in marks])

from views import *
import json
for row in (H/'first.sha256').read_text().splitlines():
    digest,name=row.split()
    assert hashlib.sha256((H/name).read_bytes()).hexdigest()==digest
current=ROOT/'analysis/dictionary/10-review/visual/symbols/current'
def load(name):
    with open(current/(name+'.tsv')) as f:
        return [r for r in csv.DictReader(f,delimiter='\t') if int(r.get('scan','88'))==88]
key=load('key')
held=load('held')
words=load('words')
book=load('locations')
result=[]
observations={r['ink']:r['guide'] for r in csv.DictReader((H/'first.tsv').open(),delimiter='\t')}
boxes={r['ink']:r['box'] for r in csv.DictReader((H/'boxes.tsv').open(),delimiter='\t')}
orig=json.JSONDecoder().raw_decode((ROOT/f'analysis/parallel/data/088.js').read_text().split('receive(88,',1)[1])[0]
originals={str(r[0]):r for r in orig}
for r in book:
    if int(r['segment'])!=12:continue
    row=originals[r['ink']]
    coords=tuple(map(int,r['box'].split()))
    if r['ink'] in boxes:assert boxes[r['ink']]==r['box']
    if not r['aliases'] and not r['part']:assert coords==tuple(row[5:9])
    if r['code']:assert r['code'] in {v['code'] for v in key}
    w=next(u for u in words if u['word']==r['word'])
    result.append(dict(initial=observations.get(r['ink'],''),**r,original_group=row[2],original_box=' '.join(map(str,row[5:9])),held=r['ink'] in {v['ink'] for v in held},before=w['before'],after=w['after'],rotation=w['rotation'],ink_ledger=w['ink']))
assert set(observations)==set(boxes)<={r['ink'] for r in result}
with open(H/'positions.tsv','w') as f:
    w=csv.DictWriter(f,fieldnames=result[0].keys(),delimiter='\t',lineterminator='\n')
    w.writeheader();w.writerows(result)
detail((1030,1100,1520,1300),3,'three')
detail((880,1120,2080,1320),2,'full')

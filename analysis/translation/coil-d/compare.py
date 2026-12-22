from views import *
import json
for row in (H/'first.sha256').read_text().splitlines():
    digest,name=row.split()
    assert hashlib.sha256((H/name).read_bytes()).hexdigest()==digest
current=ROOT/'analysis/dictionary/10-review/visual/symbols/current'
def load(name):
    with open(current/(name+'.tsv')) as f:
        return [r for r in csv.DictReader(f,delimiter='\t') if int(r.get('scan','175'))==175]
key=load('key')
held=load('held')
words=load('words')
book=load('locations')
result=[]
observations=list(csv.DictReader((H/'first.tsv').open(),delimiter='\t'))
groups=[119001,119002,119003,119004,128001,128002,128003,128003,128004,(118001,118005),(129001,129004),(129005,129006),(120001,120003)]
assert len(groups)==len(observations)
matches={}
for j,(obs,nums) in enumerate(zip(observations,groups)):
    a,b=(nums,nums) if isinstance(nums,int) else nums
    for z in range(a,b+1):
        matches.setdefault('175'+str(z),[]).append(j)
orig=json.JSONDecoder().raw_decode((ROOT/f'analysis/parallel/data/175.js').read_text().split('receive(175,',1)[1])[0]
originals={str(r[0]):r for r in orig}
for r in book:
    row=originals[r['ink']]
    coords=tuple(map(int,r['box'].split()))
    ids=matches.get(r['ink'],[])
    if not ids and int(r['segment']) not in [*range(116,124),*range(125,132)]:continue
    if not r['aliases'] and not r['part']:assert coords==tuple(row[5:9])
    if r['code']:assert r['code'] in {v['code'] for v in key}
    w=next(u for u in words if u['word']==r['word'])
    result.append(dict(initial_line=' '.join(str(i+2) for i in ids),initial_span=' / '.join(observations[i]['guide'] for i in ids),**r,original_group=row[2],original_box=' '.join(map(str,row[5:9])),held=r['ink'] in {v['ink'] for v in held},before=w['before'],after=w['after'],rotation=w['rotation'],ink_ledger=w['ink']))
assert set(matches)<={r['ink'] for r in result}
with open(H/'positions.tsv','w') as f:
    w=csv.DictWriter(f,fieldnames=result[0].keys(),delimiter='\t',lineterminator='\n')
    w.writeheader();w.writerows(result)
detail((1230,1770,1380,1870),9,'lower-detail')

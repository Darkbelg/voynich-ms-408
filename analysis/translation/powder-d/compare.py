from views import *
import json
assert hashlib.sha256((H/'first.tsv').read_bytes()).hexdigest()==(H/'first.sha256').read_text().split()[0]
current=ROOT/'analysis/dictionary/10-review/visual/symbols/current'
def load(name):
    with open(current/(name+'.tsv')) as f:
        return [r for r in csv.DictReader(f,delimiter='\t') if int(r.get('scan','172')) in t]
key=load('key')
held=load('held')
words=load('words')
book=load('locations')
result=[]
observations=list(csv.DictReader((H/'first.tsv').open(),delimiter='\t'))
groups=[(172013009,), (172013010,), (172013011,), (172013012,172013013),(172012008,),(172012009,172012010,172012011),(178012004,),(178012005,),(178012006,),(178012007,),(178012008,),(178012009,),(178012010,),(178012011,),(178013008,178013009,178013010,178013011,178013012),(180006030,180006031),(180006032,),(180006033,),(180006034,),(180006035,),(180006036,),(180005031,180005032),(180005033,),(180005034,180005035,180005036,180005037),(180005038,),(180007033,180007034),(180007035,180007036,180007037,180007038)]
assert len(groups)==len(observations)
for n,(x,y,u,v) in t.items():
    orig=json.JSONDecoder().raw_decode((ROOT/f'analysis/parallel/data/{n}.js').read_text().split(f'receive({n},',1)[1])[0]
    originals={str(r[0]):r for r in orig}
    for r in book:
        if int(r['scan'])!=n:continue
        row=originals[r['ink']]
        coords=tuple(map(int,r['box'].split()))
        a,b,c,d=coords
        i=next((k for k,ids in enumerate(groups) if int(r['ink']) in ids),None)
        if i is None and not (a<u and b<v and c>x and d>y):continue
        if not r['aliases']:assert coords==tuple(row[5:9])
        assert r['code'] in {v['code'] for v in key} and r['ink'] not in {v['ink'] for v in held}
        w=next(u for u in words if u['word']==r['word'])
        result.append(dict(initial_line=i+2 if i is not None else '',initial_span=observations[i]['guide'] if i is not None else '',**r,original_group=row[2],before=w['before'],after=w['after'],rotation=w['rotation'],ink_ledger=w['ink']))
with open(H/'positions.tsv','w') as f:
    w=csv.DictWriter(f,fieldnames=result[0].keys(),delimiter='\t',lineterminator='\n')
    w.writeheader();w.writerows(result)
for n,r in [(172,(900,1170,1260,1320)),(178,(3330,1870,3760,2110)),(180,(1730,2610,2240,2900))]:
    detail(yale(n),r,3,f'{n}-extra')
detail(yale(180),(1898,2740,2080,2875),8,'180-cups')
detail(yale(178),(3350,1940,3530,2060),8,'178-stem')
detail(yale(172),(1070,1230,1240,1310),8,'172-slants')

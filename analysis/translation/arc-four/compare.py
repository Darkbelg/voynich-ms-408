from views import *
import json
assert hashlib.sha256((H/'first.tsv').read_bytes()).hexdigest()==(H/'first.sha256').read_text().split()[0]
current=ROOT/'analysis/dictionary/10-review/visual/symbols/current'
def load(name):
    with open(current/(name+'.tsv')) as f:
        return [r for r in csv.DictReader(f,delimiter='\t') if int(r.get('scan','127')) in t]
key=load('key')
held=load('held')
words=load('words')
book=load('locations')
result=[]
observations=list(csv.DictReader((H/'first.tsv').open(),delimiter='\t'))
groups=[(27011,27015),28001,28002,28003,28004,28005,28006,(28007,28012),29006,30001,30002,30003,30004,30005,30006,(30007,30008)]
assert len(groups)==len(observations)
matches={}
for j,(obs,nums) in enumerate(zip(observations,groups)):
    a,b=(nums,nums) if isinstance(nums,int) else nums
    for z in range(a,b+1):
        matches[obs['scan']+str(z).zfill(6)]=j
for n,(x,y,u,v) in t.items():
    orig=json.JSONDecoder().raw_decode((ROOT/f'analysis/parallel/data/{n}.js').read_text().split(f'receive({n},',1)[1])[0]
    originals={str(r[0]):r for r in orig}
    for r in book:
        if int(r['scan'])!=n:continue
        row=originals[r['ink']]
        coords=tuple(map(int,r['box'].split()))
        i=matches.get(r['ink'])
        if i is None:continue
        if not r['aliases'] and not r['part']:assert coords==tuple(row[5:9])
        if r['code']:assert r['code'] in {v['code'] for v in key}
        w=next(u for u in words if u['word']==r['word'])
        result.append(dict(initial_line=i+2,initial_span=observations[i]['guide'],**r,original_group=row[2],original_box=' '.join(map(str,row[5:9])),held=r['ink'] in {v['ink'] for v in held},before=w['before'],after=w['after'],rotation=w['rotation'],ink_ledger=w['ink']))
assert set(matches)=={r['ink'] for r in result}
with open(H/'positions.tsv','w') as f:
    w=csv.DictWriter(f,fieldnames=result[0].keys(),delimiter='\t',lineterminator='\n')
    w.writeheader();w.writerows(result)
for n,center,ang in [(127,(1930,2280),-175),(132,(1590,1944),-165)]:
    tangent(yale(n),center,ang,200,120,7,f'{n}-before.png')

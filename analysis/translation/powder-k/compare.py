from views import *
import json
assert hashlib.sha256((H/'first.tsv').read_bytes()).hexdigest()==(H/'first.sha256').read_text().split()[0]
current=ROOT/'analysis/dictionary/10-review/visual/symbols/current'
def load(name):
    with open(current/(name+'.tsv')) as f:
        return [r for r in csv.DictReader(f,delimiter='\t') if int(r.get('scan','199')) in t]
key=load('key')
held=load('held')
words=load('words')
book=load('locations')
result=[]
observations=list(csv.DictReader((H/'first.tsv').open(),delimiter='\t'))
groups=[(9017,9020),9021,9022,9023,9024,9025,9026,9027,9028,9029,9030,8022,(8024,8026),(8027,8028),(10020,10021),10022,10023,10024,10025,10026,10027,10028,10029,10030,10031,10032,10033,10034,(10035,10037),9027,(9032,9037),(11032,11034)]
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
        a,b,c,d=coords
        i=matches.get(r['ink'])
        if i is None and not (a<u and b<v and c>x and d>y):continue
        if not r['aliases'] and not r['part']:assert coords==tuple(row[5:9])
        assert r['code'] in {v['code'] for v in key} and r['ink'] not in {v['ink'] for v in held}
        w=next(u for u in words if u['word']==r['word'])
        result.append(dict(initial_line=i+2 if i is not None else '',initial_span=observations[i]['guide'] if i is not None else '',**r,original_group=row[2],original_box=' '.join(map(str,row[5:9])),before=w['before'],after=w['after'],rotation=w['rotation'],ink_ledger=w['ink']))
assert set(matches)<={r['ink'] for r in result}
with open(H/'positions.tsv','w') as f:
    w=csv.DictWriter(f,fieldnames=result[0].keys(),delimiter='\t',lineterminator='\n')
    w.writeheader();w.writerows(result)
for n,region,name,scale in [(199,(720,645,840,710),'left',10),(199,(960,620,1130,705),'central',8),(183,(1390,680,1560,755),'central',8),(183,(1550,650,1690,790),'right',8),(183,(1240,670,1370,779),'left',8)]:
    detail(yale(n),region,scale,f'{n}-{name}')

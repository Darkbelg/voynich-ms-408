from view import *
import json
assert hashlib.sha256((H/'first.tsv').read_bytes()).hexdigest()==(H/'first.sha256').read_text().split()[0]
p=ROOT/'analysis/dictionary/10-review/visual/symbols/current'
def tab(name):
    with open(p/(name+'.tsv')) as f:
        return [r for r in csv.DictReader(f,delimiter='\t') if r.get('scan','121')=='121']
orig=json.JSONDecoder().raw_decode((ROOT/'analysis/parallel/data/121.js').read_text().split('receive(121,',1)[1])[0]
original={str(row[0]):row for row in orig}
key=tab('key')
held=tab('held')
words=tab('words')
book=tab('locations')
result=[]
for k,segment,deg in zip('ABCDE',[102,103,104,94,90],[143,143,143,79,53]):
    for r in book:
        if int(r['segment'])!=segment:continue
        row=original[r['ink']]
        b=tuple(map(int,r['box'].split()))
        assert b==tuple(row[5:9])
        assert r['code'] in {v['code'] for v in key} or r['ink'] in {v['ink'] for v in held}
        w=next(u for u in words if u['word']==r['word'])
        which=k
        if k=='E' and int(r['ink']) not in range(121090006,121090009) or k=='C' and r['ink']=='121104004':which+=' neighbour'
        result.append(dict(window=which,**r,original_id=row[0],original_word=row[1],original_group=row[2],original_rotation=row[4],original_box=' '.join(map(str,row[5:9])),before=w['before'],after=w['after'],local_rotation=deg,local_midpoint=' '.join(map(str,local((b[0]+b[2])/2,(b[1]+b[3])/2,deg)))))
with open(H/'positions.tsv','w') as f:
    w=csv.DictWriter(f,fieldnames=result[0].keys(),delimiter='\t',lineterminator='\n')
    w.writeheader()
    w.writerows(result)
img=Image.open(ROOT/src['file'])
for dg,reg,z,name in [(143,(230,350,380,455),8,'B2'),(53,(432,260,582,391),7,'E2')]:
    detail(img,dg,reg,z,name)

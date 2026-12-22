from views import *
import json
assert hashlib.sha256((H/'first.tsv').read_bytes()).hexdigest()==(H/'first.sha256').read_text().split()[0]
current=ROOT/'analysis/dictionary/10-review/visual/symbols/current'
def load(name):
    with open(current/(name+'.tsv')) as f:
        return [r for r in csv.DictReader(f,delimiter='\t') if int(r.get('scan','102')) in t]
key=load('key')
held=load('held')
words=load('words')
book=load('locations')
result=[]
observations=list(csv.DictReader((H/'first.tsv').open(),delimiter='\t'))
for n,(x,y,u,v) in t.items():
    orig=json.JSONDecoder().raw_decode((ROOT/f'analysis/parallel/data/{n}.js').read_text().split(f'receive({n},',1)[1])[0]
    originals={str(r[0]):r for r in orig}
    for r in book:
        if int(r['scan'])!=n:continue
        row=originals[r['ink']]
        coords=tuple(map(int,r['box'].split()))
        a,b,c,d=coords
        if not (a<u and b<v and c>x and d>y) and r['ink'] not in ['172007036','102002014']: continue
        assert coords==tuple(row[5:9])
        assert r['code'] in {v['code'] for v in key} and r['ink'] not in {v['ink'] for v in held}
        w=next(u for u in words if u['word']==r['word'])
        def overlap(o):
            l,f,q,z=map(int,o['original_box'].split())
            return max(0,min(c,q)-max(a,l))*max(0,min(d,z)-max(b,f))
        oi,o=max(((i,o) for i,o in enumerate(observations) if int(o['scan'])==n),key=lambda pair:overlap(pair[1]))
        match=overlap(o)>((c-a)*(d-b))*.12
        # Manually checked where adjacent boxes overlap or are clipped by the window.
        if r['ink']=='172007038':
            oi=21
            o=observations[oi]
            match=True
        if r['ink']=='172009038':match=False
        result.append(dict(initial_line=oi+2 if match else '',first=o['guide'] if match else '',**r,original_group=row[2],before=w['before'],after=w['after'],rotation=w['rotation'],ink_ledger=w['ink']))
with open(H/'positions.tsv','w') as f:
    w=csv.DictWriter(f,fieldnames=result[0].keys(),delimiter='\t',lineterminator='\n')
    w.writeheader();w.writerows(result)
images={n:yale(n) for n in t}
r=[('102001013',1350,462),('102002014',1469,568),('172006041',2212,763),('172007036',2097,842),('172007045',2351,810),('172007046',2398,829),('102001012',1317,481),('172007041 gap',2224,835)]
plate=Image.new('RGB',(1410,2240),'white')
d=ImageDraw.Draw(plate)
for i,(label,x,y) in enumerate(r):
    a=images[int(label[:3])].crop((x,y,x+98,y+75))
    xx=6+(i%2)*705
    yy=22+(i//2)*560
    plate.paste(a.resize((686,525),Image.Resampling.NEAREST),(xx,yy))
    d.text((xx,yy-19),f"{label}    x{x} to {x+98}   y{y} to {y+75}",fill='black')
plate.save(H/'checks.png')

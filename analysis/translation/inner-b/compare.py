from views import *
import json
for row in (H/'first.sha256').read_text().splitlines():
    digest,file=row.split()
    assert hashlib.sha256((H/file).read_bytes()).hexdigest()==digest
current=ROOT/'analysis/dictionary/10-review/visual/symbols/current'
def load(name):
    with open(current/(name+'.tsv')) as f:
        return [r for r in csv.DictReader(f,delimiter='\t') if r.get('scan','121')=='121']
orig=json.JSONDecoder().raw_decode((ROOT/'analysis/parallel/data/121.js').read_text().split('receive(121,',1)[1])[0]
original={str(row[0]):row for row in orig}
key=load('key')
held=load('held')
words=load('words')
book=load('locations')
result=[]
observations=list(csv.DictReader((H/'first.tsv').open(),delimiter='\t'))
for k,b in enumerate(t):
    line='ABCD'[k]
    w=next(u for u in words if list(map(int,u['box'].split()))==b)
    locs=[r for r in book if r['word']==w['word']]
    obs=[r for r in observations if r['line']==line]
    assert len(locs)==len(obs)
    for r,o in zip(locs,obs):
        row=original[r['ink']]
        coords=tuple(map(int,r['box'].split()))
        assert coords==tuple(row[5:9])
        assert r['code'] in {v['code'] for v in key} and r['ink'] not in {v['ink'] for v in held}
        x,y,u,v=map(int,o['local_box'].split())
        points=[yale(i,j,k) for i in [x,u] for j in [y,v]]
        lo,hi=zip(*points)
        measured=[min(lo),min(hi),max(lo),max(hi)]
        assert all(m<n for m,n in zip(measured[:2],coords[2:])) and all(m<n for m,n in zip(coords[:2],measured[2:]))
        result.append(dict(window=line,order=o['part'],first=o['guide'],first_original_box=' '.join(map(str,measured)),**r,original_group=row[2],before=w['before'],after=w['after'],rotation=w['rotation'],photo_degrees=angles[k],ink_ledger=w['ink']))
with open(H/'positions.tsv','w') as f:
    w=csv.DictWriter(f,fieldnames=result[0].keys(),delimiter='\t',lineterminator='\n')
    w.writeheader();w.writerows(result)
img=Image.open(p)
plate=Image.new('RGB',(1410,1540),'white')
d=ImageDraw.Draw(plate)
for i,(k,x,y,label) in enumerate([(0,392,515,'121109004'),(1,414,526,'121113006'),(2,395,528,'121118006'),(3,386,528,'121123006'),(2,341,538,'121118004'),(3,338,536,'121123004')]):
    c,s,m,n=coeff(k)
    a=img.transform((86,88),Image.Transform.AFFINE,(c,-s,m+(x-380)*c-(y-555)*s,s,c,n+(x-380)*s+(y-555)*c),Image.Resampling.NEAREST)
    xx=6+(i%2)*705
    yy=22+(i//2)*510
    size=(602,483)
    a=a.crop((0,0,86,69))
    plate.paste(a.resize(size,Image.Resampling.NEAREST),(xx,yy))
    d.text((xx,yy-19),f"{'ABCD'[k]}   {label}   {x} to {x+86}   {y} to {y+69}",fill='black')
plate.save(H/'checks.png')
# Two near-vertical views without angular interpolation
a=img.crop((3590,1896,3786,2010)).transpose(Image.Transpose.ROTATE_180)
d=img.crop((3160,1430,3277,1617)).transpose(Image.Transpose.ROTATE_270)
pair=Image.new('RGB',(1400,1670),'white')
for j,(im,label) in enumerate([(a,'A'),(d,'D')]):
    pair.paste(im.resize((im.width*7,im.height*7),Image.Resampling.NEAREST),(12,25+j*825))
    ImageDraw.Draw(pair).text((12,5+j*825),label,fill='black')
pair.save(H/'orthogonal.png')

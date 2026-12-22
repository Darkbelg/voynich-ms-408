"""Reconcile a frozen comparison with the current shared exports. No book changes."""
import csv,json,hashlib,math
from collections import defaultdict
from photos import here,A,root,tiff,src,indices,coordinates
current=A/'dictionary/10-review/visual/symbols/current'
def data(path):
    with open(path) as f: yield from csv.DictReader(f,delimiter='\t')
def save(path,rows):
    with open(here/path,'w') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0],delimiter='\t',lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

assert hashlib.sha256((here/'initial.tsv').read_bytes()).hexdigest()==(here/'initial.sha256').read_text().split()[0]
initial={int(r['number']):r for r in data(here/'initial.tsv')}
notes={int(r['number']):r for r in data(here/'notes.tsv')}
assert tuple(initial)==tuple(notes)==indices
regions={50+i:i for i in indices}
word={r['word']:r for r in data(current/'words.tsv') if r['scan']=='126'}
held={r['ink'] for r in data(current/'held.tsv') if r['scan']=='126'}
key={r['code'] for r in data(current/'key.tsv')}
locations=[r for r in data(current/'locations.tsv') if r['scan']=='126' and int(r['segment']) in regions]
with open(A/'parallel/outside.csv') as f:
    outside={r[1] for r in csv.reader(f) if r[0]=='126'}
assert all(r['ink'] not in outside for r in locations)
assert len(locations)==43 and len({r['ink'] for r in locations})==43
assert all(r['code']!='G13' and not r['aliases'] and not r['part'] for r in locations)
book=json.loads((A/'reading-book/readings.js').read_text().strip().removeprefix('const manuscript=').rstrip(';'))['pages'][125]
assert book['scan']==126 and book['source']==src['file']
evidence=iter(book['evidence'])
parts=defaultdict(list)
for n,kind,ws in book['lines']:
    for w,seg,bef,aft,j,ms in ws:
        for i,m in enumerate(ms):
            div,strength,reason=next(evidence)
            if seg in regions:
                parts[w,m[0]].append((n,kind,m,div,strength,reason,aft if i==len(ms)-1 else 'inside'))
assert next(evidence,None) is None
results=[]
count=defaultdict(int)
for r in locations:
    label=regions[int(r['segment'])]
    obs=initial[label]
    ink=int(r['ink'])
    ((n,k,m,div,strength,reason,aft),)=parts[int(r['word']),ink]
    assert r['status']=='form' and r['code'] in key and r['ink'] not in held
    count[label]+=1
    pos=count[label]
    personal=obs['outer_to_inner'].split()[pos-1] if label!=6 or pos<3 else ''
    match='compare positions 3–6 jointly' if not personal else 'agree' if personal==r['code'] else 'tip proposed here only' if personal.startswith('G3') and r['code']=='G3' else 'disagree'
    x,y=int(obs['tip_x']),int(obs['tip_y'])
    assert (x,y)==tuple(int(coordinates[label][k]) for k in ('tip_x_approx','tip_y_approx'))
    t=math.atan2(1726-y,1860-x)
    c,s=math.cos(t),math.sin(t)
    x0,y0,x1,y1=map(int,r['box'].split())
    u,v=(x0+x1)/2-x,(y0+y1)/2-y
    nx,ny=round(784+3*(c*u+s*v)),round(286+3*(-s*u+c*v))
    assert 60<=nx<=730 and 80<=ny<=420
    results.append(dict(label=label,row=n,kind=k,position=pos,initial=personal,comparison=match,
                        **r,rotation=word[r['word']]['rotation'],indexed_after=aft,trial_after=div,confidence=strength,
                        reason=reason,near_centre_x=nx,near_centre_y=ny,
                        photo=f'{label}-near.png',book=f'../../parallel/index.html#126/0/{ink}',
                        line_link=f'../../reading-book/index.html#126/{ink}/{m[3]}',
                        original='../../../'+src['file'],yale=src['yale_original_url']))
save('register.tsv',results)
for label in indices:
    rs=[r for r in results if r['label']==label]
    assert ' '.join(r['ink'] for r in rs)==word[rs[0]['word']]['ink']
    print(label,rs[0]['row'],rs[0]['kind'],word[rs[0]['word']]['box'],*(r['trial_after'] for r in rs))

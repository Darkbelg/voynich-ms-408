"""Reconcile the frozen reading with the book's current assignments and trial spaces."""
import csv, json, hashlib, subprocess
from collections import defaultdict
from photos import here,root,tiff,src,generate
A=root/'analysis'
current=A/'dictionary/10-review/visual/symbols/current'
def data(path):
    with open(path) as f: yield from csv.DictReader(f,delimiter='\t')
def save(path,rows):
    with open(here/path,'w') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0],delimiter='\t',lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

assert hashlib.sha256((here/'initial.tsv').read_bytes()).hexdigest()==(here/'initial.sha256').read_text().split()[0]
initial=list(data(here/'initial.tsv'))
regions=dict(zip((22,28,29,30,31,32,33,34),initial,strict=True))
word={r['word']:r for r in data(current/'words.tsv') if r['scan']=='122'}
held={r['ink'] for r in data(current/'held.tsv') if r['scan']=='122'}
key={r['code'] for r in data(current/'key.tsv')}
locations=[r for r in data(current/'locations.tsv') if r['scan']=='122' and int(r['segment']) in regions]
with open(A/'parallel/outside.csv') as f:
    outside={r[1] for r in csv.reader(f) if r[0]=='122'}
assert all(r['ink'] not in outside for r in locations)
book=json.loads((A/'reading-book/readings.js').read_text().strip().removeprefix('const manuscript=').rstrip(';'))['pages'][121]
assert book['scan']==122 and book['source']==src['file']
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
    seg=int(r['segment'])
    obs=regions[seg]
    ink=int(r['ink'])
    ps=parts[int(r['word']),ink]
    subset=ps if r['code']=='G13' else [u for u in ps if u[2][3]==int(r['part'] or 0)]
    assert len(subset)==(int(r['slants'])+2 if r['code']=='G13' else 1)
    n,k,m,div,strength,reason,aft=subset[-1]
    if r['status']=='form':assert r['code'] in key
    else:assert r['ink'] in held
    count[seg]+=1
    pos=count[seg]
    personal=obs['first_six'].split()[pos-1] if pos<=6 else ''
    match='outside first six' if not personal else 'agree' if personal==r['code'] else 'tips proposed here only' if personal.startswith('G3') and r['code']=='G3' else 'disagree'
    results.append(dict(ray=obs['ray'],row=n,kind=k,position=pos,initial=personal,comparison=match,
                        **r,rotation=word[r['word']]['rotation'],indexed_after=aft,trial_after=div,confidence=strength,
                        reason=reason,expanded=' '.join(s[2][2] or s[2][1] for s in subset),
                        trial_parts=' '.join(s[3] for s in subset),
                        photo=obs['near_file'] if pos<=6 else obs['near_file'].replace('-near','-context'),
                        book=f'../../parallel/index.html#122/0/{ink}',line_link=f'../../reading-book/index.html#122/{ink}/{subset[0][2][3]}',
                        original='../../../'+src['file'],yale=src['yale_original_url']))
save('register.tsv',results)
for r in results:
    if r['trial_after']!='none' or r['indexed_after'] not in ('inside','end'):print(r['ray'],r['position'],r['ink'],r['indexed_after'],r['trial_after'],r['confidence'],r['reason'])
generate([('star',3266,1699,250),('double',3218,1592,258),('tips',3448,1116,336)])

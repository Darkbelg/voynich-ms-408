"""Recount visual observations. Run here with Python 3, entirely offline."""
import csv, json, hashlib, os
from collections import Counter, defaultdict
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)

def read(path, sep='\t'):
    with open(path, newline='', encoding='utf-8-sig') as f:
        return list(csv.DictReader(f, delimiter=sep))

def write(path, rows):
    with open(path,'w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f, fieldnames=list(rows[0]), delimiter='\t', lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

parts=Path('../../visualize-roots/parts/observations')
bodies=read('../canisters.tsv')
assert [int(b['canister']) for b in bodies]==list(range(1,46))
assets='../../canister-parallels/assets/'
scope={b['scan'] for b in bodies}
records={r['order']:r for r in read('../../grounding/sources.tsv') if r['order'] in scope}
sources=[]
for s,r in records.items():
    p='../'+r['file']
    assert digest(p)==r['sha256']
    sources.append(dict(file=p,url=r['yale_original_url'],institution=r['institution'],version='MS 408 · '+r['yale_label']+' · '+r['status'],retrieved=r['retrieved'],sha256=r['sha256']))
assert len(sources)==12
for row in read('../../voynich-ninja/index.tsv'):
    if row['thread'] in ['406','4853']:
        i,j=int(row['start_byte_in_txt']),int(row['end_byte_exclusive'])
        with open('../../voynich-ninja/Voynich Ninja.txt','rb') as f:
            f.seek(i)
            blob=f.read(j-i)
        if row['thread']=='406':
            p='../../voynich-ninja/vessels/forum/406.txt'
            assert Path(p).read_bytes()==blob
        else:
            p='forum-4853.txt'
            Path(p).write_bytes(blob)
        sources.append(dict(file=p,url=row['source_url'],institution='ReneZ and Voynich Ninja contributors, compiled by Alexander S. Gambarian',version='Corpus Voynichianum v1.0, '+row['text_id']+', ../voynich-ninja archive bytes ['+str(i)+','+str(j)+')',retrieved='2026-12-20',sha256=digest(p)))
write('sources.tsv',sources)
inside=defaultdict(list)
for r in read('../inscriptions.tsv'):
    inside[int(r['canister'])].append([r['first_ink'],r['last_ink'],*[int(r[k]) for k in ('left','top','right','bottom')]])
assert set(inside)==set(range(19,27))|set(range(36,44)) and sum(map(len,inside.values()))==19

def area(f):
    if f.startswith(('f88','f89')):return 'ornate'
    if f.startswith(('f99','f102r')):return 'edged'
    if f.startswith(('f100','f101')):return 'plain'
    if f.startswith('f102v'):return 'stack'
    raise ValueError(f)

def profile(n):
    if 19<=n<=41:return 'column'
    if n in [4,5,6,43]:return 'steps'
    if n in [1,2,3,7,8,10,11,13,14,15,16,17]:return 'stem'
    if n in [9,12,18,42,44,45]:return 'linked'
    raise ValueError(n)

context={}
for line in Path('reader-context.md').read_text().splitlines():
    fields=[a.strip() for a in line.strip('|').split('|')]
    if len(fields)==4 and fields[0].isdigit():
        context[int(fields[0])]=(list(map(int,fields[2].split(','))),fields[3])
assert len(context)==45
gallery=[]
for b in bodies:
    n=int(b['canister'])
    s=b['scan']
    r=records[s]
    f=b['panel']
    tiff='../'+b['local_file']
    assert Path(tiff).resolve()==Path('../'+r['file']).resolve() and b['yale']==r['yale_original_url']
    box=[int(b[k]) for k in ('left','top','right','bottom')]
    W,H=int(r['width']),int(r['height'])
    loc,description=context[n]
    for x,y,z,t in [box,loc]:
        assert 0<=x<z<=W and 0<=y<t<=H
    assert (int(b['selected_lines'])==len(inside.get(n,[])))
    gallery.append(dict(id=n,scan=s,panel=f,area=area(f),profile=profile(n),internal_runs=len(inside.get(n,[])),box=box,
        context_box=loc,context=description,inside=inside.get(n,[]),width=W,height=H,detail=assets+'canister-'+str(n)+'.webp',
        page=assets+'scan-'+s+'.webp',tiff=tiff,yale=b['yale']))
write('canisters-by-area.tsv',gallery)
assert Counter(b['area'] for b in gallery)==dict(edged=14,plain=9,stack=4,ornate=18)
assert all(Path(b[k]).is_file() for b in gallery for k in ('detail','page','tiff'))
paths=sorted({b[k] for b in gallery for k in ('detail','page')})
write('views.tsv',[dict(file=p,sha256=digest(p)) for p in paths])
Path('data.js').write_text('const items = '+json.dumps(gallery,ensure_ascii=False,indent=1)+';\n')

plants={int(r['id']):r for r in read('../../plant-label-index/fragment.csv',',')}
assert set(plants)==set(range(1,242))-{39,217,228}
first=defaultdict(list)
for k in range(1,9):
    p=parts/f'{k:02}.tsv'
    for i,r in enumerate(read(p),2):
        first[int(r['id'])].append((r,str(p)+'#L'+str(i)))
assert set(first)=={n for n in plants if n>=68}
data=[]
for n,rows in sorted(first.items()):
    ((r,src),)=[pair for pair in rows if pair[0]['role']=='main']
    f=plants[n]
    data.append(dict(id=n,scan=f['scan'],folio=f['folio'],area=area(f['folio']),main=r['part'],confidence=r['confidence'],
        recorded_parts=','.join(sorted(a['part'] for a,s in rows)),source=src,**{k:f[k] for k in ('left','top','right','bottom')}))
write('plant-check.tsv',data)
counts=[]
for key in ('f99','f100','f101','f102r','f102v2','f102v1','edged','plain','stack'):
    a=[r for r in data if r['folio'].startswith(key) or r['area']==key]
    c=Counter(r['main'] for r in a)
    clear=Counter(r['main'] for r in a if r['confidence']=='clear')
    counts.append(dict(section=key,drawings=len(a),roots=c['root'],leaves=c['leaf'],heads=c['head'],clear=sum(clear.values()),clear_roots=clear['root'],
        clear_leaves=clear['leaf'],clear_heads=clear['head'],root_only=sum(r['recorded_parts']=='root' for r in a),any_leaf=sum('leaf' in r['recorded_parts'] for r in a)))
write('counts.tsv',counts)
if Path('parts-a.tsv').exists() and Path('parts-b.tsv').exists():
    a,b=[{int(r['id']):r for r in read('parts-'+name+'.tsv')} for name in 'ab']
    assert set(a)==set(b)=={n for n in plants if n<68}
    rows=[]
    for n,r in sorted(a.items()):
        s=b[n]
        f=plants[n]
        rows.append(dict(id=n,scan=f['scan'],folio=f['folio'],main_a=r['main'],main_b=s['main'],agreed=r['main']==s['main'],
            both_clear=r['confidence']==s['confidence']=='clear',
            root_and_leaf_a={r['main'],r['extra']}=={'root','leaf'},root_and_leaf_b={s['main'],s['extra']}=={'root','leaf'},**{k:f[k] for k in ('left','top','right','bottom')}))
    write('earlier-plants.tsv',rows)
    print('f88–89',Counter((r['main_a'],r['main_b']) for r in rows))
    print('clear',Counter((r['main_a'],r['main_b']) for r in rows if r['both_clear']))

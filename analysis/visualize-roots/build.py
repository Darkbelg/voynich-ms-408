"""Build the offline data file from observations, locations and the local visual book."""
import csv,sys,json,collections
from pathlib import Path
from prepare import rows,read,box,HERE,parts,files
sys.path.insert(0,str(HERE.parent/'grounding'))
from study import corpus
def tsv(p):
    with open(p) as f:return list(csv.DictReader(f,delimiter='\t'))
def rect(s):return list(map(int,s.split(','))) if s and s!='-' else None
def tags(s):return s.split() if s!='-' else []
def save(n,data):
    with open(n,'w') as f:
        out=csv.DictWriter(f,fieldnames=data[0].keys(),delimiter='\t',lineterminator='\n')
        out.writeheader();out.writerows(data)
traits={}
for part,(lo,hi) in parts.items():
    expected={f'H{i:03}' if part>='h' else str(i) for i in range(lo,hi+1) if i not in (217,228)}
    rows_here=tsv(f'readers/{part}.tsv')
    assert set(r['id'] for r in rows_here)==expected and len(expected)==len(rows_here),part
    for r in rows_here:
        assert len(r)==7 and r['description'] and all(r.values()),r
        b=rect(r['basebox'])
        assert bool(b)==bool(tags(r['base'])),r
        if b: assert 0<=b[0]<b[2]<=100 and 0<=b[1]<b[3]<=100,r
        traits[r['id']]=dict(note=r['description'],caveat='' if r['caveat']=='-' else r['caveat'],basebox=b,
                              reader=part,**{k:tags(r[k]) for k in ('base','blade','head')})
entries={}
for r in rows:
    id=r['id']
    entries[id]=dict(id=id,n=int(r['scan']),folio=r['folio'],pos=r['position'],box=box(r),**traits[id])
assert len(entries)==306
seen=set()
for f in sorted(Path('morphology').glob('*.tsv')):
    for r in tsv(f):
        id=r['id']
        assert len(r)==5 and all(r.values()) and id not in seen and entries[id]['reader']==f.stem,r
        seen.add(id)
        entries[id]['flora']=[r[k] if r[k]!='-' else '' for k in ('base','foliage','apex','limits')]
assert seen==set(entries)
flora=[]
for e in entries.values():
    flora.append(dict(id=e['id'],folio=e['folio'],position=e['pos'],scan=e['n'],box=','.join(map(str,e['box'])),
        **dict(zip(('base','foliage','upper_structures','limits'),e['flora'])),plain_description=e['note'],
        **{k+'_tags':' '.join(e[k]) for k in ('base','blade','head')},yale=files[str(e['n'])]['yale_original_url']))
save('botanical-index.tsv',flora)
scans=sorted(set(e['n'] for e in entries.values()))
sources=[r for r in tsv('../grounding/sources.tsv') if int(r['order']) in scans]
assert len(scans)==len(sources)
save('sources.tsv',sources)
pages={int(r['order']):dict(label=r['yale_label'],file=r['file'],url=r['yale_original_url'],w=int(r['width']),h=int(r['height'])) for r in sources}
book=json.loads(Path('../parallel/book.js').read_text()[11:].rstrip(';\n'))['pages']
for n in scans:pages[n]['splits']=book[n-1].get('splits',[])
prior={}
for r in read('../root-to-page/comparisons.csv'):
    if r['x'] not in entries or r['y'] not in entries:continue
    edge=prior.setdefault(r['x'],{}).setdefault(r['y'],dict(level=r['level'],voices=[]))
    if r['reader']!='earlier' or not edge['voices']:
        import re
        def display(text):
            return re.sub(r'\bY\b','the large drawing',re.sub(r'\bX\b','the small drawing',text))
        edge['voices'].append([display(r[k]) for k in ('reader','grade','part','support','objection')])
points={}
for f in sorted(Path('points').glob('*.tsv')):
    for r in tsv(f):
        i,j=r['small'],r['large']
        assert i in entries and j in entries and r['kind'] in ('shared','different'),r
        loc=[float(r[k]) for k in 'xyuv']
        assert len(r)==9 and all(0<=a<=100 for a in loc),r
        points.setdefault(i+'/'+j,[]).append([r['kind'],r['title'],r['detail'],*loc])
inkrows={r['id']:r for f in Path('../plant-label-index').glob('ink_?.tsv') for r in tsv(f)}
runs=corpus(scans)
# Locate by the existing placement window, independent of the run's transcription.
def intersects(w,b):
    if not b:return False
    return b[0]<=w.x<=b[2] and b[1]<=w.y<=b[3]
def record(w):
    return dict(id=w.r,ink=int(w.items[0][2]),strict=w.strict,
       box=[min(int(m[7]) for m in w.items),min(int(m[8]) for m in w.items),
            max(int(m[9]) for m in w.items),max(int(m[10]) for m in w.items)],
       signs=[[m[5],m[4] or m[3],int(m[2]),int(m[6])] for m in w.items])
herbs=[k for k in entries if k.startswith('H')]
texts=collections.defaultdict(list)
for h in herbs:
    e=entries[h]
    for w in runs[e['n']].values():
        if intersects(w,e['box']) and '?' not in w.seq:
            texts[w.seq].append((h,w))
ink={}
for i,e in entries.items():
    if i.startswith('H'):continue
    a=inkrows[i];b=rect(a['box'])
    found=[w for w in runs[e['n']].values() if intersects(w,b)]
    r=ink[i]=dict(box=b,place=a['confidence'],note=a['note'],runs=[record(w) for w in found],hits={})
    if len(found)==1 and '?' not in found[0].seq:
        for h,w in texts[found[0].seq]:
            r['hits'].setdefault(h,[]).append(record(w))
    elif b:print('check',i,b,[w.r for w in found])
print('Placement windows',collections.Counter((r['place'],len(r['runs'])) for r in ink.values()))
assert ink['69']['runs'][0]['id']==17510301
assert 'H080' not in ink['69']['hits']
extras=[dict(id=r['id'],n=int(r['scan']),box=box(r),text=r['observation']) for r in read('../root-to-page/audit/additions.csv') if int(r['scan'])>=175]
judgments={}
for path in sorted(Path('trial').glob('reader-*.tsv')):
    for r in tsv(path):
        key=tsv('trial/key.tsv')
        k=next(d for d in key if d['test']==r['test'])
        judgments.setdefault(k['small'],[]).append([path.stem[-1],k.get(r['choice'],'-'),r['reason']])
atlas=dict(entries=entries,pages=pages,prior=prior,points=points,ink=ink,extras=extras,judgments=judgments,tests={r['small']:r['test'] for r in tsv('trial/key.tsv')})
Path('atlas.js').write_text('const atlas='+json.dumps(atlas,ensure_ascii=False,separators=(',',':'))+';\n')
print(len(points),'paired annotations,',len(judgments),'separate trials')

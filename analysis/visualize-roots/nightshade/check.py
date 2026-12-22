"""Read the second export and test the five lines by the third vessel."""
from pathlib import Path
import csv, json, os, sys, hashlib
from collections import Counter, defaultdict
HERE=Path(__file__).resolve().parent
os.chdir(HERE)
sys.path.insert(0,str(HERE/'../../grounding'))
from study import corpus,WORDS,read
def save(p,rows):
    with open(p,'w') as f:
        out=csv.DictWriter(f,fieldnames=rows[0],delimiter='\t',lineterminator='\n')
        out.writeheader();out.writerows(rows)
def digest(f):
    with open(f,'rb') as s:return hashlib.file_digest(s,'sha256').hexdigest()
data=list(read('originals/comparisons.tsv'))
v=json.loads(Path('../atlas.js').read_text()[12:].strip(' ;\n'))
items={}
for r in data:
    key=r['link'].split('#')[1]
    a,h,*extra=key.split('/')
    assert (a,h)==(r['drawing'],r['plant'])
    for k,b,f in ((a,'box','folio'),(h,'plant_box','plant_folio')):
        assert v['entries'][k]['box']==list(map(int,r[b].split(','))) and v['entries'][k]['folio']==r[f]
    items[key]=dict(state=r['judgment'],note=r['note'])
old=json.loads(Path('../across/originals/export.json').read_text())
assert len(items)==len(data)==26 and all(items[k]==r for k,r in old.items())
assert len({r['drawing'] for r in data})==26
assert {'203/H072/features/leaf','204/H001'}<=items.keys()
Path('originals/export.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n')
large=sorted(set(int(r['scan']) for r in read('../../plant-label-index/herbal.csv',',')))
assert len(large)==126
book=corpus(range(3,206))
metadata={int(z['word']):z for z in read(WORDS)}
def eligible(w):
    return '?' not in w.seq and metadata[w.r]['status']!='held run' and w.r not in (12606601,15705907)
def describe(w):
    return dict(**w.details(),box=metadata[w.r]['box'],signs=''.join(m[5] for m in w.items),usable=int(eligible(w)),firm=int(w.strict))
runs=[w for w in book[180].values() if 19<=w.segment<=23]
assert len(runs)==44
by=defaultdict(list)
for n in large:
    for w in book[n].values():
        if eligible(w):by[w.seq].append(w)
result=[]
for w in runs:
    matches=by.get(w.seq,[]) if eligible(w) else []
    result.append(dict(**describe(w),large_scans=len({h.n for h in matches}),
        f37v=' '.join(str(h.r) for h in matches if h.n==74),
        f1v=' '.join(str(h.r) for h in matches if h.n==4)))
save('lines.tsv',result)
save('targets.tsv',[describe(w) for n in (74,4) for w in book[n].values()])
print('lines',Counter(w.segment for w in runs),'usable',sum(eligible(w) for w in runs))
for w in result:
    if w['f1v'] or w['f37v']:print(w['run'],w['seq'],w['large_scans'],w['f37v'],'|',w['f1v'])
rank=[]
for n in large:
    nr=[w for w in book[n].values() if eligible(w)]
    shared={w.seq for w in runs if eligible(w)}&{w.seq for w in nr}
    tight={w.seq for w in runs if w.strict and eligible(w)}&{w.seq for w in nr if w.strict}
    rank.append(dict(scan=n,distinct=len(shared),firm=len(tight),
        groups=' / '.join(sorted(' '.join(t) for t in shared))))
save('other-scans.tsv',rank)
for n in [74,4]:
    hit=next(r for r in rank if r['scan']==n)
    print(n,hit, sum(r['distinct']>=hit['distinct'] and r['scan']!=n for r in rank))
for j in range(19,24):
    part=[w for w in runs if w.segment==j]
    print(j,len(part),sum('possible' not in w.after for w in part),len([w for w in part if w.strict]))
print('ordered',[(a['run'],b['run']) for a,b in zip(result,result[1:]) if a['f37v'] and b['f1v']])
print('reverse',[(a['run'],b['run']) for a,b in zip(result,result[1:]) if a['f1v'] and b['f37v']])
sources=[]
for x in read('../../grounding/sources.tsv'):
    if int(x['order']) in [4,74,175,180,183]:
        sources.append(dict(file='../'+x['file'],institution=x['institution'],version=x['image_id'],original=x['yale_original_url'],retrieved=x['retrieved'],checked='2026-12-20',sha256=x['sha256']))
for x in read('../../reproductive-tests/05-recipes/sources.csv',','):
    if x['path'].startswith('originals/pal/') or x['path'].endswith(('green.pdf','vatican.json')):
        path=os.path.relpath(Path('../../reproductive-tests/05-recipes')/x['path'])
        sources.append(dict(file=path,institution=x['creator'],version=x['version_or_location'],original=x['url'],retrieved=x['retrieved'],checked='2026-12-20',sha256=x['sha256']))
for x in sources:assert digest(x['file'])==x['sha256'],x['file']
save('sources.tsv',sources)
print('Verified',len(sources),'source files')

# Recheck the rare-looking overlap after dropping the spacing assumption.
q=book[180][18001908].seq
assert q==book[4][402002].seq==('G7','G87','G54')
stretches=[]
for n,page in book.items():
    for w in page.values():
        if not eligible(w):continue
        for j in range(len(w.seq)-len(q)+1):
            if w.seq[j:j+len(q)]==q:
                stretches.append(dict(**describe(w),large=int(n in large),offset=j,whole=int(w.seq==q)))
save('stretch.tsv',stretches)
for group in [stretches,[r for r in stretches if r['large']]]:
    print('whole',sum(r['whole'] for r in group),'including longer',len(group),'different scans',len({r['scan'] for r in group}))
print('firm',sum(r['whole'] and r['firm'] for r in stretches))


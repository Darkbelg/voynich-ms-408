"""Reproduce the overlap checks for the one-plant comparisons. No transcript search."""
import csv, gzip, hashlib, json, os
from itertools import product
from pathlib import Path
os.chdir(Path(__file__).parent)
def read(path):
    with open(path) as f:return list(csv.DictReader(f,delimiter='\t'))
def save(path,rows):
    with open(path,'w') as f:
        out=csv.DictWriter(f, fieldnames=rows[0],delimiter='\t',lineterminator='\n')
        out.writeheader()
        out.writerows(rows)
def digest(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()
originals=[]
for r in read('../../grounding/sources.tsv'):
    if int(r['order']) not in {161,162,163,164,*range(175,183)}: continue
    r['file']='../'+r['file']
    assert digest(r['file'])==r['sha256']
    r['checked']='2026-12-20'
    originals.append(r)
assert len(originals)==12
save('sources.tsv',originals)
atlas_path=Path('../../visualize-roots/atlas.js')
snapshot=Path('../../visualize-roots/across/originals/reading.json.gz')
formula='../../recipe-parallels/formulas/formulas.tsv'
save('inputs.tsv',[dict(file=str(p),sha256=digest(p)) for p in (snapshot,atlas_path,formula,'../../plant-label-index/fragment.csv','../inscriptions.tsv')])
atlas=json.loads(atlas_path.read_text()[12:].strip(' ;\n'))['ink']
words,projected=json.loads(gzip.decompress(snapshot.read_bytes()))
meta={int(r['word']):r for r in words}
book={k:tuple('?' if a[6]=='1' else a[3] for a in m) for n,k,m in projected if k not in (12606601,15705907)}
full={k:q for k,q in book.items() if '?' not in q and meta[k]['status']!='held run'}
assert len(full)==37314
exterior={x['id']:i for i,z in atlas.items() for x in z['runs'] if x['id'] in book}
opening=book[17513401][:3]
assert opening==book[17604601][:3]==('G3','G87','G54')
def detail(k):
    return dict(drawing=exterior.get(k,''),run=k,groups=' '.join(book[k]),ink=meta[k]['ink'],box=meta[k]['box'],before=meta[k]['before'],after=meta[k]['after'])
save('outside.tsv',[detail(k) for k in exterior if book[k][:3]==opening])
save('positions.tsv',[detail(k) for k in (17513301,17610401,17513401,17604601,17810101,17501301,18011201,18011301,18011101)])
print('covered draws',len(atlas),'short inscriptions',len(exterior),'eligible for 3',sum(len(book[k])>=3 and '?' not in book[k][:3] for k in exterior))
print('possible exterior',[(exterior[k],k) for k in exterior if len(book[k])>=3 and all(a==b or a=='?' for a,b in zip(book[k],opening))])
print('all with opening',sum(q[:3]==opening for q in full.values()))
print('single drawings',[(r['canister'],r['panel']) for r in read(formula) if r['count']=='1'])
tests=[]
for bar,slant,body in product(('G5','G2'),((),('G8',)),('G87','G57')):
    tests.append(('26 conditional',('G87',bar)+slant+('G54',body,'G63')))
for k in (17513401,17604601,17810101):
    tests.append((str(k),book[k]))
out=[]
for site,q in tests:
    matches=[k for k,m in full.items() if m==q]
    interior=[k for k,m in full.items() if len(m)>len(q) and any(m[i:i+len(q)]==q for i in range(len(m)-len(q)+1))]
    out.append(dict(site=site,trial=' '.join(q),whole=len(matches),whole_runs=' '.join(map(str,matches)),inside_longer=len(interior),longer_runs=' '.join(map(str,interior))))
save('search.tsv',out)
save('openings.tsv',[detail(k) for k,q in full.items() if q[:3]==opening])
save('candidate-captions.tsv',[detail(k) for k in exterior if len(book[k])>=3 and all(a==b or a=='?' for a,b in zip(book[k],opening))])
save('single-drawings.tsv',[r for r in read(formula) if r['count']=='1'])
counts=[]
for name,coll in [('Atlas assigned',exterior),('All fully classified',full)]:
    eligible=[k for k in coll if len(book[k])>=3 and '?' not in book[k][:3]]
    counts.append(dict(scope=name,runs=len(coll),three_classified=len(eligible),matches=sum(book[k][:3]==opening for k in eligible)))
save('counts.tsv',counts)

"""Reproduce the two new comparisons and the score-band check from the exported seeds."""
import csv,json,sys,os,hashlib,subprocess
from pathlib import Path
from collections import Counter
os.chdir(Path(__file__).parent)
def read(p):
    with open(p) as f:return list(csv.DictReader(f,delimiter='\t'))
def save(p,rows):
    with open(p,'w') as f:
        out=csv.DictWriter(f,fieldnames=rows[0],delimiter='\t',lineterminator='\n');out.writeheader();out.writerows(rows)
def load(p):return json.loads(Path(p).read_text().split('=',1)[1].strip(' ;\n'))
atlas=load('../atlas.js')
parts=load('../top-five.js')
entries=atlas['entries']
raw=read('originals/comparisons.tsv')
picked={}
for item in raw:
    k=item['link'].split('#')[1]
    a,h,*etc=k.split('/')
    assert (a,h)==(item['drawing'],item['plant'])
    for i,attr in [(a,''),(h,'plant_')]:
        assert entries[i]['box']==list(map(int,item[attr+'box'].split(',')))
        assert entries[i]['folio']==item[attr+'folio']
    picked[k]=dict(state=item['judgment'],note=item['note'])
old=json.loads(Path('../nightshade/originals/export.json').read_text())
assert len(raw)==len(picked)==28 and old.items()<=picked.items() and picked.keys()-old.keys()=={'213/H042','222/H110'}
Path('originals/export.json').write_text(json.dumps(picked,ensure_ascii=False,indent=2)+'\n')
rows=[]
for i,choices in parts.items():
    # The gallery breaks ties with the main part, then root, leaf and head.
    part=max([t for t in ('root','leaf','head') if t in choices],key=lambda t:(choices[t]['items'][-1]['score'],choices[t]['main']))
    g=choices[part]['items'];m=g[-1];score=m['score']
    wins=[','.join(c['id'] for c in g if sum(c['readings'][r])==max(sum(o['readings'][r]) for o in g)) for r in (0,1)]
    gap=score-g[-2]['score']
    rows.append(dict(drawing=int(i),part=part,score=score,first=m['id'],next=g[-2]['id'],gap=gap,
                     readerA=wins[0],readerB=wins[1],same_unique=int(wins[0]==wins[1]==m['id']),
                     band='8–10' if score>=8 else '7.5' if score==7.5 else '7' if score==7 else 'Below 7',
                     saved=next((k for k in picked if k.startswith(i+'/')),'')))
rows.sort(key=lambda t:(-t['score'],t['drawing']))
save('ranked.tsv',rows)
for b in dict.fromkeys(r['band'] for r in rows):
    s=[r for r in rows if r['band']==b]
    print(b,len(s),'same unique top',sum(r['same_unique'] for r in s),'gap ≤0.5',sum(r['gap']<=.5 for r in s),'saved',sum(bool(r['saved']) for r in s))
print([r for r in rows if r['drawing'] in (213,222)])
# Use the live book without assuming a word boundary. Keep unknowns, never search across one.
sys.path.insert(0,str(Path('../../grounding').resolve()))
from study import corpus
pages=corpus([45,109,180,181])
runs=[]
for n in (45,109,180,181):
    for w in pages[n].values():
        if n>109 and w.r not in [18012201,18111001]:continue
        runs.append(dict(**w.details(),box=' '.join(str(fn(int(t[j]) for t in w.items)) for fn,j in zip([min,min,max,max],[7,8,9,10]))))
save('passages.tsv',runs)
checks=[]
for i,group,query in [(213,'book prefix','87 64 57 54 87 64 57'),(213,'reader prefix','87 64 57 54 75 64 57'),(213,'initial four','87 64 57 54'),
       (222,'three cups','296 296 296 87 63'),(222,'bridge left','2 296 87 63'),(222,'bridge right','296 2 87 63')]:
    target=45 if i==213 else 109
    q=tuple('G'+g for g in query.split());whole=[];inside=[]
    for w in pages[target].values():
        if w.seq==q:whole.append(w.r)
        if any(w.seq[j:j+len(q)]==q for j in range(len(w.seq)-len(q)+1)):inside.append(w.r)
    checks.append(dict(drawing=i,scan=target,test=group,groups=' '.join(q),whole=' '.join(map(str,whole)),anywhere_within_run=' '.join(map(str,inside))))
print(checks);save('tests.tsv',checks)
sources=[r for r in read('../../grounding/sources.tsv') if int(r['order']) in (45,109,180,181,27,85,37,112,182,179,176,162)]
for r in sources:
    r['file']='../'+r['file']
    with open(r['file'],'rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==r['sha256']
save('sources.tsv',sources)


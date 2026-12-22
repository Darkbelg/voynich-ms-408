"""Reconcile export with the visual gallery, write coordinate-only reader aids."""
from pathlib import Path
import csv, json, os, hashlib
HERE=Path(__file__).resolve().parent
os.chdir(HERE)
def read(file,sep='\t'):
    with open(file) as s:return list(csv.DictReader(s,delimiter=sep))
def save(p,rows):
    with open(p,'w') as f:
        out=csv.DictWriter(f,fieldnames=rows[0],delimiter='\t',lineterminator='\n')
        out.writeheader();out.writerows(rows)
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
import sys,gzip
from collections import Counter,defaultdict
sys.path.insert(0,str(HERE/'../../grounding'))
from study import corpus,WORDS,Run
frozen='../last-pairs/originals/'
assert sha(frozen+'export.json')=='1421dd77361aad43c9f42897990767093999363f9132d820bcc6d6613462b108'
assert sha(frozen+'comparisons.tsv')=='4ae6f6cb26cafc04a650e537d291fa27f1a268c136b3a8bf2b33eb7c1886c63e'
def js(p):return json.loads(Path(p).read_text().split('=',1)[1].strip(' ;\n'))
atlas=js('../atlas.js')
top=js('../top-five.js')
herb={x['id']:x for x in read('../../plant-label-index/herbal.csv',',')}
rows={int(x['drawing']):int(x['row']) for x in read('../../reproductive-tests/05-recipes/rows.csv',',')}
pairs={}
for path in json.loads(Path(frozen+'export.json').read_text()):
    k,h,*special=path.split('/')
    part=special[-1] if special else next(t for t,x in top[k].items() if any(o['id']==h for o in x['items']))
    pairs[int(k)]=dict(path=path,h=h,part=part,row=rows[int(k)],folio=herb[h]['folio'],target=int(herb[h]['scan']),n=atlas['entries'][k]['n'])
pairs=dict(sorted(pairs.items()))
assert len(pairs)==28 and {(int(r['drawing']),r['plant']) for r in read(frozen+'comparisons.tsv')}=={(i,t['h']) for i,t in pairs.items()}
snapshot=Path('reading.json.gz')
if snapshot.exists():
    rows,items=json.loads(gzip.decompress(snapshot.read_bytes()))
    meta={int(r['word']):r for r in rows}
    book=defaultdict(dict)
    for n,r,marks in items:
        book[n][r]=Run(n,r,meta[r],marks)
else:
    book=corpus(range(3,206))
    rows=read(WORDS)
    meta={int(r['word']):r for r in rows}
    items=[[n,r,w.items] for n,page in book.items() for r,w in page.items()]
    snapshot.write_bytes(gzip.compress(json.dumps([rows,items],ensure_ascii=False,separators=(',',':')).encode(),compresslevel=5,mtime=0))
    inputs=[str(WORDS.relative_to(HERE.parent.parent)),'grounding/display.cjs','grounding/study.py','parallel/book.js','parallel/viewer.js']
    inputs.extend(f'parallel/data/{n:03}.js' for n in range(3,206))
    save('reading-inputs.tsv',[dict(file='../../'+f,sha256=sha('../../'+f)) for f in inputs])
panels=defaultdict(list)
for r in read('../../../inventory/panels.csv',','):panels[int(r['scan'])].append(r)
sources={int(r['order']):r for r in read('../../grounding/sources.tsv')}
runs={w.r:w for a in book.values() for w in a.values()}
def ok(w):return w.r not in [12606601,15705907] and meta[w.r]['status']!='held run' and '?' not in w.seq
def symbols(w):return ''.join('?' if m[6]=='1' else m[5] for m in w.items)
def groups(w):return ' '.join(w.seq)
def box(w):return tuple(fn(int(m[j]) for m in w.items) for j,fn in [(7,min),(8,min),(9,max),(10,max)])
if __name__=='__main__':
    for i,t in pairs.items():
        print(i,t['folio'],t['part'],[(r['id'],symbols(runs[int(r['id'])]),groups(runs[int(r['id'])]),runs[int(r['id'])].strict) if int(r['id']) in runs else r['id'] for r in atlas['ink'][str(i)]['runs']])
    for n in range(175,183):
        s=defaultdict(list)
        for w in book[n].values():s[w.segment].append(w)
        print(n,' '.join(f'{a}:{int(min(w.x for w in v))}-{int(max(w.x for w in v))}y{int(sum(w.y for w in v)/len(v))}' for a,v in sorted(s.items()) if a<100))


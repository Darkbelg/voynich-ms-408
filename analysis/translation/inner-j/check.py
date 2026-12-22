"""Reconcile local, pre-inventory judgements with the project's working inventory."""
import csv
from hashlib import sha256
from pathlib import Path
import sys
import io
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
GUIDE=ROOT/'analysis/dictionary/10-review/visual/reader-guide'
ALT=ROOT/'analysis/parallel/review/late-guide'
CUR=GUIDE.parent/'symbols/current'
def digest(path):
    h=sha256()
    with open(path,'rb') as f:
        for b in iter(lambda:f.read(1<<20),b''):
            h.update(b)
    return h.hexdigest()
def rows(path):
    with open(path,encoding='utf-8') as f:
        yield from csv.DictReader(f,delimiter=',' if path.suffix=='.csv' else '\t')
def table(path,items):
    x=io.StringIO()
    w=csv.DictWriter(x,fieldnames=items[0].keys(),delimiter='\t',lineterminator='\n')
    w.writeheader()
    w.writerows(items)
    if '--write' in sys.argv:
        (HERE/path).write_text(x.getvalue())
    else:
        assert (HERE/path).read_text()==x.getvalue(),path
for line in (HERE/'before.sha256').read_text().splitlines():
    expected,name=line.split()
    assert digest(HERE/name)==expected
# scan, first catalogue ID, requested crop, rotation for initial reading, wider view
areas={
'A':(43,43003001,'300 505 725 705',0,'0 305 1070 905'),
'B':(127,127047001,'1430 2680 1685 2950',-155,'1085 2480 2030 3150'),
'C':(130,130128001,'5370 1500 5580 1735',119,'5025 1300 5925 1935'),
'D':(131,131038001,'1210 1510 1450 1770',-90,'865 1310 1795 1970'),
'E':(172,172004020,'1250 610 1600 800',0,'905 410 1945 1000')}
images={int(r['order']):r for r in rows(ROOT/'index.csv')}
src=ROOT/'analysis/rescan/shared/sources.tsv'
old={int(r['scan']):r for r in rows(src)}
files={r['path']:r['archive'] for r in rows(ROOT/'archive-index.tsv')}
sources=[]
for a,(s,_,crop,angle,context) in areas.items():
    i=images[s]
    assert digest(ROOT/i['file'])==i['sha256']==old[s]['sha256']
    assert old[s]['original']==i['yale_original_url']
    sources.append(dict(local_set=a,scan=s,folio=i['yale_label'],institution=old[s]['institution'],
        collection='Beinecke MS 408',version=old[s]['version'],retrieved=old[s]['retrieved'],
        file_from_here='../../../'+i['file'],original=i['yale_original_url'],sha256=i['sha256'],
        archive=files[i['file']],window=crop,context=context,degrees_ccw=angle))
table('sources.tsv',sources)
for guide in (GUIDE,ALT):
    assert not {int(r['scan']) for r in rows(guide/'examples.tsv')} & {v[0] for v in areas.values()}
obs=list(rows(HERE/'observations.tsv'))
first={r['id']:r for r in rows(HERE/'readings.tsv')}
ids={r['id']:str(areas[r['id'][0]][1]+int(r['id'][1:])-1) for r in obs}
needed=set(ids.values())
assert len(ids)==len(needed)==len(first)==33
locs=[r for r in rows(CUR/'locations.tsv') if r['ink'] in needed]
assert len(locs)==len(needed)
by_id={r['ink']:r for r in locs}
words={r['word']:r for r in rows(CUR/'words.tsv') if r['word'] in {s['word'] for s in locs}}
held={r['ink'] for r in rows(CUR/'held.tsv')}
key={r['code']:r for r in rows(CUR/'key.tsv')}
result=[]
for o in obs:
    q=o['id']
    n=ids[q]
    b=by_id[n]
    c=first[q]['initial_group']
    w=words[b['word']]
    assert n in w['ink'].split() and b['scan']==o['scan']==w['scan']
    l,t,r,d=map(int,b['box'].split())
    assert int(o['x0'])<r and int(o['x1'])>l and int(o['y0'])<d and int(o['y1'])>t
    eq=(c[:2] if c in ['G3a','G3b','G3u'] else c)==b['code']
    result.append(dict(id=q,initial=c,base_agreement=int(eq),
        **{k:b[k] for k in ('scan','folio','segment','panels','ink','aliases','part','box','code','variant','slants','return_variant','contact','tentative','status','word')},
        held=int(n in held),key_kind=key[b['code']]['kind'],key_total=key[b['code']]['occurrences'],
        **{'run_'+k:w[k] for k in ('before','after','rotation','status')}))
table('comparison.tsv',result)
inputs=[ROOT/'index.csv',ROOT/'archive-index.tsv',src]+[p/f for p in (GUIDE,ALT) for f in ('definitions.tsv','key.png','examples.tsv')]+[GUIDE/'variants.png']+[CUR/(f+'.tsv') for f in ('locations','words','held','key')]
table('inputs.tsv',[dict(file_from_root=str(p.relative_to(ROOT)),sha256=digest(p)) for p in inputs])
print(len(sources),'TIFF hashes checked.',len(words),'runs.',len(result),'locations. Discrepancies:',[r['id'] for r in result if not r['base_agreement']])

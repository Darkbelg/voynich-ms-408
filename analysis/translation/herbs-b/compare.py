"""Append current visual book locations separately from the photographic reading."""
from scans import *
p=ROOT/'analysis/dictionary/10-review/visual/symbols/current'
samples={
'A':(701302,701303,701304),'B':(702406,702407,702408),'C':(4301605,4301606,4301607),
'D':(17201303,17201304,17201305),'E':(17200405,17200406,17200407),'F':(17201201,17201202,17201203)}
query={**targets,**extra}
def table(name,rows):
    with open(H/name,'w',encoding='utf-8',newline='') as f:
        out=csv.DictWriter(f,fieldnames=rows[0],delimiter='\t',lineterminator='\n')
        out.writeheader()
        out.writerows(rows)
for fn in ['first','more']:
    assert hashlib.sha256((H/(fn+'.tsv')).read_bytes()).hexdigest()==(H/(fn+'.sha256')).read_text().split()[0]
observedtips={7013009:'G3b',7013015:'G3a',7013021:'G3a',7024018:'G3a',43016017:'G3a',43016020:'G3b',172013010:'G3a',172013013:'G3b',172004021:'G3b',172004027:'G3a',172004032:'G3b',172012003:'G3b'}
def from_tsv(file):return list(csv.DictReader(file.open(),delimiter='\t'))
words={int(r['word']):r for r in from_tsv(p/'words.tsv') if r['word'].isdigit()}
locations=from_tsv(p/'locations.tsv')
catalogue={int(r['ink']):r for r in from_tsv(p.parent.parent/'g3/catalogue.tsv')}
held={r['ink'] for r in from_tsv(p/'held.tsv')}
key=set(r['code'] for r in from_tsv(p/'key.tsv'))
review=[]
cases=[]
for t,groups in samples.items():
    s,a,b,c,d=query[t]
    chosen=[w for w in groups if list(map(int,words[w]['box'].split()))==[a,b,c,d]]
    if t=='F':assert not chosen;chosen=[groups[0]]
    assert len(chosen)==1
    w=chosen[0]
    prev=words.get(w-1)
    first=w==groups[0]
    word=words[w]
    nxt=words[w+1]
    left=a-int(prev['box'].split()[2]) if not first else ''
    right=int(nxt['box'].split()[0])-c
    ids=word['ink'].split()[int(first):]
    cases.append(dict(window=t,scan=s,folio=word['folio'],query=' '.join(map(str,(a,b,c,d))),ink=' '.join(ids),word=w,word_box=word['box'],word_before=word['before'],word_after=word['after'],box_left_gap=left,box_right_gap=right))
    for r in locations:
        if int(r['word']) not in groups:continue
        n=int(r['ink'])
        assert r['code'] in key and r['ink'] not in held
        if r['code']=='G3':assert catalogue.get(n,{}).get('code','')==r['variant']
        review.append(dict(window=t,target=int(r['ink'] in ids),**r,observed_tip=observedtips.get(n,'')))
table('book.tsv',review)
table('windows.tsv',cases)
provenance={int(r['order']):r for r in csv.DictReader(open(ROOT/'analysis/dictionary/10-review/corpus/sources.csv'))}
sources=[]
for s in sorted({v[0] for v in query.values()}):
    r=provenance[s]
    assert all(r[k]==v for k,v in R[s].items())
    assert hashlib.sha256((ROOT/r['file']).read_bytes()).hexdigest()==r['sha256']
    sources.append({**r,'file':'../../../'+r['file']})
table('sources.tsv',sources)

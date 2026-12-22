"""Test the caption beside drawing 94 against the live default visual book. Run with python3 test.py."""
from pathlib import Path
import collections, json, os, sys
HERE=Path(__file__).resolve().parent
os.chdir(HERE)
sys.path.insert(0,str(HERE/'../../grounding'))
from study import corpus,read,save

Q=('G3','G87','G54','G63','G57','G63','G75')
P,M=Q[:3],Q[3:6]
splits={'before_tail':Q[:6],'first_four':Q[:4],'last_three':Q[4:],'last_four':Q[3:],
        'no_tall_start':Q[1:],'inner_five':Q[1:6],'middle_split':Q[:4]+('G296','G8')+Q[5:]}
herbs=list(read('../../plant-label-index/herbal.csv',','))
ids=sorted(set(int(r['scan']) for r in herbs))
assert len(ids)==126 and len(herbs)==134 and 175 not in ids
sources={int(r['order']):r for r in read('../sources.tsv')}
book=corpus(ids+[175])
assert book[175][17513401].seq==Q
for n in [174,175]:
    raw=Path(f'../../parallel/data/{n}.js').read_text()
    marks=json.loads(raw.split(',',1)[1].split(');')[0])
    save(f'locations-{n}.tsv',[dict(ink=m[0],left=m[5],top=m[6],right=m[7],bottom=m[8]) for m in marks])
    missing={str(m[0]) for m in marks if int(m[1])//100%1000<900}-{m[2] for w in book[n].values() for m in w.items}
    print('outside projection, scan',n,sorted(missing))
    save(f'book-{n}.tsv',[w.details() for w in book[n].values()])
    # 175005038 is consolidated under 175005037 in parallel/cups.tsv.
    assert missing==({'175005038'} if n==175 else set())

def lines(ws):
    # A segment is one continuous line or a separate piece of writing. Keep gap metadata on runs.
    grouped=collections.defaultdict(list)
    for w in ws:grouped[w.segment].append(w)
    return [[(w,j,s) for w in sorted(runs,key=lambda z:z.r) for j,s in enumerate(w.seq)] for runs in grouped.values()]

def windows(blocks,k):
    for line in blocks:
        for i in range(len(line)-k+1): yield line[i:i+k]

def seq(span):return tuple(e[2] for e in span)
def same_run(span):return span[0][0].r==span[-1][0].r
def exact(span):return same_run(span) and len(span[0][0].seq)==len(span)
def strict(span):return exact(span) and span[0][0].strict
def codes(a):return ' '.join(a)
def record(span):
    w=span[0][0]
    ms=[u.items[i] for u,i,s in span]
    box=[f(int(m[j]) for m in ms) for f,j in [(min,7),(min,8),(max,9),(max,10)]]
    return dict(scan=w.n,folio=sources[w.n]['yale_label'],segment=w.segment,run=w.r,ink=ms[0][2],last=ms[-1][2],
                seq=codes(seq(span)),extent='whole' if exact(span) else 'within' if same_run(span) else 'across',
                strict=int(strict(span)),box=','.join(map(str,box)),
                link=f'../../parallel/index.html#{w.n}/0/{ms[0][2]}')

def compatible(s,q):
    return all(a==b or a=='?' for a,b in zip(s,q))
def one(s,q):
    # One insertion, deletion or substitution anywhere within an uninterrupted span.
    if len(s)==len(q):return sum(a!=b for a,b in zip(s,q))<=1
    a,b=sorted([s,q],key=len)
    return any(b[:j]+b[j+1:]==a for j in range(len(b)))

def count(blocks,query):
    found=[s for s in windows(blocks,len(query)) if seq(s)==query]
    return len(found)

def metrics(n,ws):
    blocks=lines(ws)
    t=dict(scan=n,label=sources[n]['yale_label'],runs=len(ws),strict_runs=sum(w.strict for w in ws),
           unclassified=sum(s=='?' for w in ws for s in w.seq),groups=sum(map(len,blocks)))
    full=list(windows(blocks,len(Q)))
    hits=[s for s in full if seq(s)==Q]
    t.update(whole=sum(exact(s) for s in hits),firm=sum(strict(s) for s in hits),any_gap=len(hits),
             wildcard=sum(compatible(seq(s),Q) for s in full),
             one_edit=sum(one(seq(s),Q) for k in (6,7,8) for s in windows(blocks,k) if '?' not in seq(s)))
    t.update({k:count(blocks,q) for k,q in splits.items()})
    for key,q in [('opening',P),('hook',M)]:
        ss=[s for s in windows(blocks,3) if seq(s)==q]
        segs={s[0][0].segment for s in ss}
        t[key+'_any']=len(ss)
        t[key+'_within']=sum(same_run(s) for s in ss)
        t[key+'_whole']=sum(exact(s) for s in ss)
        t[key+'_firm']=sum(strict(s) for s in ss)
        t[key+'_rows']=len(segs)
        t[key+'_three_rows']=int(any({j+1,j+2}<=segs for j in segs if j<98))
    # No cherry-picking the anchor. Count every contiguous substring in common.
    t['longest']=max((k for k in range(1,8) if any(seq(span) in {Q[j:j+k] for j in range(8-k)} for span in windows(blocks,k))),default=0)
    return t

stats=[metrics(n,list(book[n].values())) for n in ids]
save('pages.tsv',stats)
for t in stats:
    if t['scan'] in (174,34,87):print(t)
print('scan-level totals')
for k in list(stats[0])[6:]:print(k,sum(t[k] for t in stats),sum(t[k]>0 for t in stats))
print('longest in common',collections.Counter(t['longest'] for t in stats))
print('3 hook rows',[(t['scan'],t['label']) for t in stats if t['hook_three_rows']])
print('all near within 1 edit',[(t['scan'],t['label']) for t in stats if t['one_edit']])
near=[]
fragments=[]
for n in ids+[175]:
    blocks=lines(book[n].values())
    for k in (6,7,8):
        for span in windows(blocks,k):
            if '?' not in seq(span) and one(seq(span),Q):near.append(record(span))
    for k in range(3,8):
        subsets={Q[j:j+k] for j in range(8-k)}
        for s in windows(blocks,k):
            if seq(s) in subsets:fragments.append(record(s))
save('near.tsv',near)
save('pieces.tsv',fragments)
print('f96v fragments',[(s['ink'],s['seq'],s['extent']) for s in fragments if s['scan']==174])
print('local paragraph')
below=[w for w in book[175].values() if 13<=w.segment<=18]
print(metrics(175,below))
print('f99r matches outside label',[(s['ink'],s['seq']) for s in near if s['scan']==175 and s['segment']!=134])

# Secondary comparisons after seeing the three-row repetition. Every triple, no preferred code.
clusters=[]
for n in ids:
    triples=collections.defaultdict(lambda:collections.defaultdict(list))
    for span in windows(lines(book[n].values()),3):
        seg=span[0][0].segment
        if seg>=100 or '?' in seq(span):continue
        triples[seq(span)][seg].append(span)
    for motif,d in triples.items():
        for j in sorted(d):
            if j+1 not in d or j+2 not in d:continue
            stacks=[d[t] for t in (j,j+1,j+2)]
            clusters.append(dict(scan=n,folio=sources[n]['yale_label'],seq=codes(motif),first_row=j,
                inside_each=int(all(any(same_run(s) for s in row) for row in stacks)),
                whole_each=int(all(any(exact(s) for s in row) for row in stacks)),
                examples=' / '.join(' '.join(record(s)['ink'] for s in row) for row in stacks)))
save('three-lines.tsv',clusters)
print('scan with any triple on three main lines',len({r['scan'] for r in clusters}),len({r['scan'] for r in clusters if r['inside_each']}))
print('max counts',sorted([(t['hook_any'],t['label']) for t in stats],reverse=True)[:6])
# Test placement and specificity against the other captions on f99r–102v.
allsmall=corpus(range(175,183))
atlas=json.loads(Path('../atlas.js').read_text()[12:].strip(' ;\n'))
all7=set()
for n in ids:
    all7.update(seq(s) for s in windows(lines(book[n].values()),7) if '?' not in seq(s))
caps=[]
for k,v in atlas['ink'].items():
    if v['place']!='clear' or len(v['runs'])!=1:continue
    a=v['runs'][0]
    w=allsmall[atlas['entries'][k]['n']][a['id']]
    if '?' in w.seq:continue
    caps.append(dict(drawing=k,scan=w.n,first=w.items[0][2],seq=codes(w.seq),length=len(w.seq),strict=int(w.strict),
             hook=int(M in [w.seq[j:j+3] for j in range(len(w.seq)-2)]),
             prefix=int(w.seq[:3]==P),full_hit_if_seven=int(w.seq in all7) if len(w.seq)==7 else ''))
save('captions.tsv',caps)
print('clear single labels',len(caps),sum(r['hook'] for r in caps),'with middle')
print('clear 7-group',len([r for r in caps if r['length']==7]),sum(r['full_hit_if_seven']==1 for r in caps))
print('opening count scan 175',sum(w.segment<=18 and w.before=='start' and w.seq[:3]==P for w in book[175].values()))
# Wider masks on the target only. Unknown patches between their neighbours can span 0–3 signs.
def flex_test(ws):
    import re
    hits=[]
    for block in lines(ws):
        for i in range(len(block)):
            for sub in [block[i:i+k] for k in range(1,min(11,len(block)-i+1))]:
                if '?' not in seq(sub):continue
                pat=''.join('(?:G[0-9]+ ){0,3}' if s=='?' else s+' ' for s in seq(sub))
                if re.fullmatch(pat,codes(Q)+' '):hits.append(record(sub))
    return hits
print('f96v flexible patches',flex_test(book[174].values()))
print('longest total >=4',sum(t['longest']>=4 for t in stats))
print('row 7 opener',book[175][17500701].details())
print('herbal aggregate',sum(t['runs'] for t in stats),sum(t['groups'] for t in stats))
target=lines(book[174].values())
jar=book[175][17513301].seq
assert jar==('?', 'G3','G296','G87','G54','G64','G75')
# Keep the unknown initial form out of the vessel test and check the remaining six.
# Also test the two readers' tentative first group, and the short opener on row 13.
options={'vessel_rest':jar[1:], 'vessel_guess':('G75',)+jar[1:],
         'vessel_short':('G57',)+jar[1:],
         'vessel_middle':jar[1:-1],
         'vessel_short_end':('G75',)+jar[1:-1]+('G57',),
         'vessel_both_short':('G57',)+jar[1:-1]+('G57',),
         'vessel_first_four':('G75',)+jar[1:4],
         'paragraph_start':book[175][17501301].seq+book[175][17501302].seq,
         'above_bend':Q, **splits}
choices=[]
for name,q in options.items():
    spans=[s for s in windows(target,len(q)) if compatible(seq(s),q)]
    choices.append(dict(reading=name,seq=codes(q),exact=sum(seq(s)==q for s in spans),
                        with_unknown=len(spans),ink=' '.join(s[0][0].items[s[0][1]][2] for s in spans)))
save('alternatives.tsv',choices)
print('variants with hits',[(r['reading'],r['with_unknown']) for r in choices if r['with_unknown']])
vessel=[]
jar_variants=[]
for n in ids:
    blocks=lines(book[n].values())
    for s in windows(blocks,5):
        if seq(s)==jar[1:-1]:
            w,i,_=s[0]
            z,j,_=s[-1]
            jar_variants.append(dict(**record(s),left=w.seq[i-1] if i else '-',
                right=z.seq[j+1] if j+1<len(z.seq) else '-',
                seven=int(same_run(s) and len(w.seq)==7 and i==1)))
    for key in ('vessel_guess','vessel_short','vessel_short_end','vessel_both_short','vessel_rest','vessel_first_four'):
        q=options[key]
        for s in windows(blocks,len(q)):
            if seq(s)==q:vessel.append(dict(reading=key,**record(s)))
            elif key=='vessel_rest' and compatible(seq(s),q):
                vessel.append(dict(reading='vessel_rest_with_unknown',**record(s)))
save('vessel.tsv',vessel)
save('vessel-middle.tsv',jar_variants)
print('vessel middle',len(jar_variants),'on',len({r['scan'] for r in jar_variants}),'scans')
print('vessel whole',collections.Counter((r['left'],r['right']) for r in jar_variants if r['seven']))
for key in ('vessel_guess','vessel_short','vessel_short_end','vessel_both_short','vessel_rest','vessel_rest_with_unknown','vessel_first_four'):
    found=[r for r in vessel if r['reading']==key]
    print(key,'scans',len({r['scan'] for r in found}),'within',len({r['scan'] for r in found if r['extent']!='across'}))
print('vessel prefix on f96v',[(r['ink'],r['extent']) for r in vessel if r['scan']==174])
for k in (80,94):
    q=tuple(next(s for s in caps if s['drawing']==str(k))['seq'].split())
    print(k,'matches on f51r',count(lines(book[101].values()),q))
assert [r['ink'] for r in vessel if r['reading']=='vessel_rest']==['101013023']
assert [r['ink'] for r in vessel if r['reading']=='vessel_guess']==['101013022']
assert not any(r['reading']=='vessel_short' for r in vessel)
assert not any(r['reading']=='vessel_both_short' for r in vessel)
assert [(r['scan'],r['extent']) for r in vessel if r['reading']=='vessel_short_end']==[(111,'across'),(160,'across')]
assert sum(r['seven'] for r in jar_variants)==1 and len({r['scan'] for r in jar_variants})==11
assert not flex_test(book[174].values()) and not stats[-1]['one_edit']
assert len(caps)==67 and sum(r['hook'] for r in caps)==11
assert sum(r['length']==7 for r in caps)==6 and not any(r['full_hit_if_seven'] for r in caps)
assert {r['scan'] for r in clusters if r['seq']==codes(M)}=={174}
assert len({r['scan'] for r in clusters if r['inside_each']})==121
assert not any(t['any_gap'] for t in stats)
assert len(stats)==126 and stats[-1]['scan']==174 and stats[-1]['longest']==3
assert {r['scan'] for r in near if r['scan']!=175}=={62,86}
assert sum(t['hook_any']>0 for t in stats)==46 and sum(t['hook_within']>0 for t in stats)==30


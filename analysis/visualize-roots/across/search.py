"""Whole runs, projected shapes and alternative readings, with an explicit position audit."""
from prepare import *
import sys
from collections import defaultdict, Counter
sys.path.insert(0,str(HERE/'../../grounding'))
from study import corpus,WORDS,Run
import gzip
# Freeze the exact shape projection and spacing inputs used in the report. Other
# projects may continue to revise G groups while a comparison is under review.
snapshot=Path('originals/reading.json.gz')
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
    save('originals/reading-inputs.tsv',[dict(file='../../'+f,sha256=sha('../../'+f)) for f in inputs])
panels=defaultdict(list)
for r in read('../../../inventory/panels.csv',','):panels[int(r['scan'])].append(r)
plants={(int(r['scan']),r['folio']) for r in read('../../plant-label-index/herbal.csv',',')}
wheel={int(w):'f'+z['wheel'] for z in read('../../grounding/lunar-actions/label_test.tsv') for w in z['runs'].split()}
def section(n,f):
    if (n,f) in plants:return 'plant'
    if 121<=n<=126:return 'sky'
    if 127<=n<=134:return 'zodiac'
    if 161<=n<=164 or 175<=n<=182:return 'jars'
    if 135<=n<=154:return 'baths'
    if 183<=n<=205:return 'final'
    if 155<=n<=158 or n==114:return 'diagrams'
    return 'other'
def box(w):
    return [fn(int(m[j]) for m in w.items) for j,fn in zip(range(7,11),(min,min,max,max))]
def inside(w,b):
    return b[0]<=w.x<b[2] and b[1]<=w.y<b[3]
def panel(w):
    x,y,a,b=box(w)
    def overlap(j):
        return max(0,min(a,int(j['right']))-max(x,int(j['left'])))*max(0,min(b,int(j['bottom']))-max(y,int(j['top'])))
    return wheel.get(w.r) or 'f'+max(panels[w.n],key=overlap)['panel']
runs={w.r:w for page in book.values() for w in page.values()}
by=defaultdict(list)
eligible={}
omit=Counter()
for w in runs.values():
    if meta[w.r]['status']=='held run':omit['held']+=1;continue
    if w.r in (12606601,15705907):omit['other overlap']+=1;continue
    if '?' in w.seq:omit['unresolved']+=1;continue
    w.panel=panel(w)
    w.section=section(w.n,w.panel)
    eligible[w.r]=w
    by[w.seq].append(w)
print('corpus',len(runs),dict(omit),'eligible',len(eligible),'firmer gaps',sum(w.strict for w in eligible.values()))
def info(w):
    return dict(**w.details(),panel=w.panel,section=w.section,firm=int(w.strict),box=','.join(map(str,box(w))),signs=''.join(m[5] for m in w.items))
def codes(q):return ' '.join(q)
def contains(q,seq):
    return any(seq[i:i+len(q)]==q for i in range(len(seq)-len(q)+1))
def fragments(q,other):
    for k in range(len(q),0,-1):
        spans=sorted({q[i:i+k] for i in range(len(q)-k+1) if contains(q[i:i+k],other)})
        if spans:return spans
    return [()]
def cap(i):
    return [runs[r['id']] for r in v['ink'][str(i)]['runs']]
queries=[];locations=[];near=[]
def test(i,name,q,plant,origin=()):
    target=v['entries'][plant]
    on=[w for w in eligible.values() if w.n==target['n']]
    hits=by[q]
    other=[w for w in hits if w.r not in origin]
    sections=Counter(w.section for w in other)
    onhits=[w for w in on if w.seq==q]
    parts=[w for w in on if contains(q,w.seq)]
    scored=[(w,fragments(q,w.seq)) for w in on]
    length=max([len(ss[0]) for w,ss in scored],default=0)
    shared=set()
    for w,ss in scored:
        if len(ss[0])==length and length>=2:
            shared.update(ss)
            near.append(dict(drawing=i,test=name,target=plant,common=' / '.join(map(codes,ss)),**info(w)))
    for w in hits:
        locations.append(dict(drawing=i,test=name,target=plant,source=int(w.r in origin),**info(w)))
    row=dict(drawing=i,test=name,target=plant,scan=target['n'],page=target['folio'],query=codes(q),origin=' '.join(map(str,origin)),
        other=len(other),firm=sum(w.strict for w in other),pages=len({(w.n,w.panel) for w in other}),
        on_scan=len(onhits),on_picture=sum(inside(w,target['box']) for w in onhits),in_longer=sum(w.seq!=q for w in parts),
        longest=length,shared=' / '.join(sorted(map(codes,shared))),**{s:sections[s] for s in 'plant jars baths zodiac sky final diagrams other_section'.split()})
    row['other_section']=sections['other']
    queries.append(row)
    print(i,name,plant,'elsewhere',len(other),'firm',row['firm'],'on scan',len(onhits),'longer',row['in_longer'],'best',row['shared'])
for pair in selected:
    i=pair['drawing']; h=pair['plant']
    for j,w in enumerate(cap(i)):
        assert w.seq==tuple(t[1] for t in v['ink'][i]['runs'][j]['signs'])
        test(i,'primary' if i!='240' else ['left','right'][j],w.seq,h,[w.r])
def alt(i,name,s,h):
    test(str(i),name,tuple('G'+g for g in s.split()),h,[w.r for w in cap(i)])
alt(80,'cup and slant','87 296 8 63 87','H102')
alt(87,'next inscription','87 296 3 296 75','H119')
alt(212,'open bowl','3 296 87 54 64 57 63 9 64','H033')
alt(212,'closed bowl','3 296 87 54 64 57 63 87 64','H033')
alt(212,'omit trace','3 87 54 64 57 63 87 64','H033')
alt(240,'joined','54 87 63 57 54 87 64 75','H034')
alt(240,'neighbour','75 7 2 87 54 64 75','H034')
for h in ('H125','H054','H048'):
    if h!='H125':alt(234,'other drawing','87 3 296 87 64 75',h)
    alt(234,'tailed','54 3 296 87 64 75',h)
    alt(234,'foot','87 3 87 64 75',h)
    alt(234,'tailed foot','54 3 87 64 75',h)
    alt(234,'omit initial','3 296 87 64 75',h)
test('124','reverse visual lead',cap(124)[0].seq,'H125',[cap(124)[0].r])
save('queries.tsv',queries);save('locations.tsv',locations);save('closest.tsv',near)
print('local checks',[(r,runs[r].seq) for r in [18210201,18200301,18210601,17512601]])
# One observation per distinct caption. Leave uncertain placements out of this check.
controls=[]
for i,d in v['ink'].items():
    if d['place']!='clear' or len(d['runs'])!=1:continue
    w=cap(i)[0]
    if w.r not in eligible:continue
    part=[t for t,k in p[i].items() if k['main']]
    controls.append(dict(drawing=i,main=' '.join(part),parts=' '.join(p[i]),chosen=next((r['part'] for r in selected if r['drawing']==i),''),**info(w)))
save('controls.tsv',controls)
print('controls',len(controls),len(set(r['run'] for r in controls)),Counter(r['main'] for r in controls))
for t in ('root','leaf','head'):
    pool={r['run']:r['seq'].split() for r in controls if r['main']==t}
    print(t,len(pool),Counter(code for s in pool.values() for code in set(s)).most_common(10))
print('common',set.intersection(*(set(r['seq'].split()) for r in controls if r['chosen']=='root')))

# Compare shared fragments with every page that supplies a large drawing.
# Each scan counts once even if two herbal drawings occupy the same surface.
large=sorted(set(n for n,f in plants))
frags=[];highlights={}
for row in queries:
    if row['test'] not in ('primary','left','right','joined','omit trace'):continue
    q=tuple(row['query'].split())
    for key in row['shared'].split(' / '):
        if not key: continue
        shared=tuple(key.split())
        hits=[w for w in eligible.values() if contains(shared,w.seq)]
        photos=sorted({w.n for w in hits if w.n in large})
        frags.append(dict(drawing=row['drawing'],test=row['test'],target=row['target'],fragment=key,
            position='prefix' if q[:len(shared)]==shared else 'suffix' if q[-len(shared):]==shared else 'internal',
            large_scans=len(large),found=len(photos),anywhere=len(hits),on_target=sum(w.n==row['scan'] for w in hits),
            scans=' '.join(map(str,photos))))
save('fragments.tsv',frags)
# The visually proposed alternative crops. No inferred continuation past gaps.
examples=[18210101,18210201,18200301,16700207,9500503,12100202,12701502,18503007,3600804,71,3701102,17711201]
for i in selected:
    examples += [w.r for w in cap(i['drawing'])]
for z in ('117','87','234'):
    examples.extend(next(w.r for w in by[cap(z)[0].seq] if w.section==k and w.strict)
                    for k in ['plant','final'] if any(w.section==k and w.strict for w in by[cap(z)[0].seq]))
for r in examples:highlights[r]=info(eligible[r])
# Sensitivity check for editing across spaces. Concatenate consecutive runs
# within a single segment, never skip an unresolved group or hidden run.
order={r:j for j,r in enumerate(meta)}
adjacent=[]
uncertain=[]
for row in queries:
    q=tuple(row['query'].split()); n=row['scan']
    words=list(book[n].values())
    for j,w in enumerate(words):
        if meta[w.r]['status']=='held run':continue
        for offset in range(len(w.seq)):
            chain=[w]; parts=w.seq[offset:]; boundaries=[]
            for nxt in words[j+1:]:
                if len(parts)>=len(q) or nxt.segment!=w.segment or meta[nxt.r]['status']=='held run':break
                if order[nxt.r]!=order[chain[-1].r]+1:break
                boundaries.append(chain[-1].after)
                parts+=nxt.seq;chain.append(nxt)
            seg=parts[:len(q)]
            if len(seg)!=len(q):continue
            rec=dict(drawing=row['drawing'],test=row['test'],target=row['target'],n=n,query=codes(q),found=codes(seg),runs=' '.join(str(t.r) for t in chain),offset=offset,boundaries=' '.join(boundaries))
            if seg==q and boundaries:adjacent.append(rec)
            if seg.count('?')==1 and all(a==b or a=='?' for a,b in zip(seg,q)):uncertain.append(rec)
for name,rows in [('across-gaps',adjacent),('one-unknown',uncertain)]:
    if rows:save(name+'.tsv',rows)
    else: Path(name+'.tsv').write_text('\t'.join(rec)+'\n')
    print(name,len(rows))
print('exact on both f28v and f93r',[(codes(seq),len(hits)) for seq,hits in by.items() if {167,56}<={w.n for w in hits}])
print('firm',[(s, sum(w.strict for w in by[cap('234')[0].seq] if w.section==s))for s in ('zodiac','sky')])
# Account for being free to choose the best part of the inscription on each other scan.
sub=defaultdict(set)
for w in eligible.values():
    if w.n not in large:continue
    for i in range(len(w.seq)):
        for j in range(i+2,len(w.seq)+1):
            sub[w.seq[i:j]].add(w.n)
ranks=[]
for row in queries:
    if row['test'] not in ('primary','left','right','joined','omit trace'):continue
    q=tuple(row['query'].split())
    hits=set()
    for i in range(len(q)-row['longest']+1):hits.update(sub[q[i:i+row['longest']]])
    ranks.append(dict(drawing=row['drawing'],test=row['test'],at_least=row['longest'],scans=len(hits),total=len(large),photos=' '.join(map(str,sorted(hits)))))
save('ranks.tsv',ranks)
# Treat the unlabelled three alike, irrespective of how convincing their pictures look.
# Fixed line windows nearest the stem, defined by reader observations before matching.
prose=[]
for i,n,line,t in [(152,178,10,45),(203,180,23,74),(206,180,28,64)]:
    for w in eligible.values():
        if w.n!=n or w.segment!=line:continue
        targets=[z for z in by[w.seq] if z.n==t]
        pool={z.n for z in by[w.seq] if z.n in large}
        prose.append(dict(drawing=i,target=t,hit=' '.join(str(z.r) for z in targets),scans=len(pool),**info(w)))
        if targets:
            for a in [w,*targets]:highlights[a.r]=info(a)
    for scan in [t]:
        a={r['run'] for r in prose if r['drawing']==i}
        count={n:len({runs[r].seq for r in a if any(w.n==n for w in by[runs[r].seq])}) for n in large}
        print(i,'eligible',len(a),'hits',count[t],'other pages as good',sum(x>=count[t] for x in count.values())-1)
save('prose.tsv',prose)
for w in eligible.values():
    if w.r==4401904 or w.n in large and contains(('G64','G57','G63','G87'),w.seq):
        highlights[w.r]=info(w)
save('examples.tsv',list(highlights.values()))
joint=[dict(occurrences=len(hits),**info(w)) for seq,hits in by.items() if {167,56}<={w.n for w in hits} for w in hits if w.n in (167,56)]
save('shared-pages.tsv',joint)

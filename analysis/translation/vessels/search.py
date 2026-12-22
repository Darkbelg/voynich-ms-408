"""Reproduce the vessel concordance. Python 3, no dependencies."""
import csv, json, re, itertools, hashlib
from pathlib import Path
from collections import defaultdict, Counter
D=Path(__file__).resolve().parent
A=D.parent.parent
ROOT=A.parent
VC=A/'vessel-comparison'
FORM=A/'recipe-parallels/formulas'
CUR=A/'dictionary/10-review/visual/symbols/current'
inputs=set()
def rows(p):
    inputs.add(p)
    with p.open() as f: yield from csv.DictReader(f,delimiter=',' if p.suffix=='.csv' else '\t')
def export(name, data):
    data=list(data)
    if not data: raise ValueError(name)
    with (D/(name+'.tsv')).open('w') as f:
        out=csv.DictWriter(f,fieldnames=data[0],delimiter='\t',lineterminator='\n')
        out.writeheader()
        out.writerows(data)
    print(name,len(data),flush=True)
def join(s):return ' '.join(map(str,s))
def box(items):
    x,y,u,v=zip(*(i[5] for i in items))
    return (min(x),min(y),max(u),max(v))
def codes(items,variant=False,raw=False):
    return tuple('?' if (i[4] and not raw) else (i[2] if variant and i[2] else i[1]) for i in items)
def render(items):
    return dict(ink=join(i[0] for i in items),box=join(box(items)),groups=join(codes(items)),tentative=join(i[1] if i[4] else '-' for i in items),
                variants=join(i[2] or '-' for i in items),parts=join(i[3] or '-' for i in items),
                aliases='|'.join(join(i[6]) if len(i)>6 else '-' for i in items))
def vessel(n):return f'V{int(n):02d}'
def drawings(s):return [f'F{int(i):03d}' for i in re.findall(r'#(\d+)',s)]
def src(scan):
    r=yale[scan]
    return dict(local_file='../../../'+r['file'],yale=r['yale_original_url'])
yale={int(r['order']):r for r in rows(ROOT/'index.csv')}
# Published reading book uses inventory.cjs --mode parts with layout row joins.
reading=A/'reading-book/readings.js'
inputs.add(reading)
book=json.loads(reading.read_text().split('=',1)[1].strip().rstrip(';'))
whole={}
catalogue={}
for r in rows(CUR/'locations.tsv'):
    if r['code']=='G13': whole[int(r['ink'])]=r
    if r['status'] in {'form','open'}: catalogue[int(r['ink']),int(r['part'] or 0)]=(r['code'] or '?',r['variant'],int(r['tentative']))
assert len(whole)==int(next(r for r in rows(CUR/'key.tsv') if r['code']=='G13')['occurrences'])
held={int(r['ink']) for r in rows(CUR/'held.tsv')}
wordlist={int(r['word']):r for r in rows(CUR/'words.tsv')}
runs={};lines=[];entry=set();trial={};trial_starts=set();by_scan=defaultdict(list)
for p in book['pages']:
    scan=p['scan']; div=iter(p['divisions']); first=True; ev=iter(p['evidence']); next_trial=True
    for n,k,rs in p['lines']:
        lines.append((scan,n,k,rs))
        for r in rs:
            w=r[0];boundary=next(div)
            runs[w]=r
            by_scan[scan].append(w)
            assert int(wordlist[w]['scan'])==scan
            if k=='line':
                if first:entry.add(w)
                first=boundary not in ('','possible','clear','join','wide')

            for j,i in enumerate(r[5]):
                e=next(ev)
                why=boundary if j==len(r[5])-1 else ''
                trial[w,j]=e[0] if e else ('none' if why in ('','wide','join') else 'space' if why in ('possible','clear') else 'stop')
                if k=='line':
                    if next_trial:trial_starts.add((w,j))
                    next_trial=trial[w,j]=='stop'
                if i[0] not in whole:assert catalogue[i[0],i[3]]==(i[1],i[2],i[4]),i
    assert next(div,None) is None
print('Current trial starts on 183–205',sum(183<=int(wordlist[w]['scan'])<=205 for w,j in trial_starts))
assert len(runs)==sum(len(p['divisions']) for p in book['pages'])
del catalogue
def compact(items):
    out=[]
    for i in items:
        if i[0] not in whole:out.append(i);continue
        if i[3]!=1:continue
        wr=whole[i[0]]
        out.append([i[0],'G13','',0,int(wr['tentative']),list(map(int,wr['box'].split()))]+i[6:])
    return out
def folio(scan):return wordlist[by_scan[scan][0]]['folio']
# The supplement retains exterior runs selected by the shelf readers, including doubtful plant forms.
obj={r['object']:r for t in ('vessels','vessels-late') for r in rows(A/'shelf-study'/(t+'.tsv'))}
f={vessel(r['canister']):r for r in rows(FORM/'formulas.tsv')}
alts=defaultdict(dict)
for r in rows(FORM/'alternatives.tsv'):alts[vessel(r['canister'])][r['variant']]=drawings(r['formula'])
inside=defaultdict(list);outside=defaultdict(list)
for r in rows(VC/'inscriptions.tsv'):
    w=int(r['run']); inside[vessel(r['canister'])].append(w)
    assert join(codes(runs[w][5]))==r['book_codes']
for v,d in obj.items():
    if d['label_box']=='-' or inside[v]:continue
    a,b,c,e=map(int,d['label_box'].split(','))
    for w in by_scan[int(d['scan'])]:
        x,y,u,z=box(runs[w][5])
        if a<=(x+u)/2<=c and b<=(y+z)/2<=e:outside[v].append(w)
    assert outside[v],v
# Additional detached marks noted separately in clusters/neighbors.md
for v,x,y,u,z in [('V27',425,150,710,245),('V28',645,2010,830,2120),('V29',1180,730,1380,830),('V33',835,145,1060,235),('V34',855,835,990,945)]:
    for w in by_scan[int(obj[v]['scan'])]:
        a,b,c,d=box(runs[w][5])
        if x<=(a+c)/2<=u and y<=(b+d)/2<=z:outside[v].append(w)
vessels={};queries=[]
for d in rows(VC/'clusters/canisters-by-area.tsv'):
    v=vessel(d['id']); sc=int(d['scan']); o=obj[v];g=f[v]
    vessels[v]=dict(vessel=v,scan=sc,folio=d['panel'],box=join(json.loads(d['box'])),drawings=join(drawings(g['formula'])),
                    alternatives=json.dumps(alts[v],separators=(',',':')),status=g['status'],area=d['area'],profile=d['profile'],context=d['context'],
                    construction=o['observation'],ambiguity=o['alternative'],enclosed_runs=join(inside[v]),nearby_runs=join(outside[v]),
                    **src(sc),context_box=join(json.loads(d['context_box'])),grouping=g['note'])
    assert int(d['internal_runs'])==len(inside[v])
assert len(vessels)==45 and len({i for r in vessels.values() for i in r['drawings'].split()})==227
assert len({i for r in vessels.values() for i in r['drawings'].split()}|{i for a in alts.values() for vs in a.values() for i in vs})==238
export('vessels',vessels.values())
export('related',(dict(vessel=v,scan=int(o['scan']),folio=folio(int(o['scan'])),box=o['box'].replace(',',' '),drawings=o['nearby'],
                       construction=o['observation'],ambiguity=o['alternative'],nearby_runs=join(outside[v]),**src(int(o['scan']))) for v,o in obj.items() if v.startswith('X')))
for v,o in sorted(obj.items(),reverse=False):
    sc=int(o['scan'])
    for w in inside[v]+outside[v]:
        items=runs[w][5]; info=render(items)
        site='related' if v.startswith('X') else 'enclosed' if w in inside[v] else 'nearby'
        queries.append(dict(vessel=v,scan=sc,folio=vessels[v]['folio'] if v in vessels else folio(sc),site=site,run=w,**info,**src(sc),whole_G13=join(codes(compact(items))),
                            held=join(i[0] for i in items if i[0] in held),before=runs[w][2],after=runs[w][3],label_box=o['label_box'] if v not in ('V27','V28','V29','V33','V34') else 'see neighbors.md'))
export('inscriptions',queries)
assert sum(q['site']=='enclosed' for q in queries)==19
qby={q['run']:q for q in reversed(queries)}
# Match inside physical rows, preserving all run boundaries. At a ring seam only the indexed direction is searched.
def stream(fold=False):
    pos=[]; chars=[]; raw=[]
    for sc,n,k,rs in lines:
        for r in rs:
            t=compact(r[5]) if fold else r[5]
            for j,i in enumerate(t):
                pos.append((sc,n,k,r[0],j,len(t),i))
                chars.append(encode('?' if i[4] else i[1]))
                raw.append(encode(i[1]))
        chars.append('\n');raw.append('\n');pos.append(None)
    return ''.join(chars),''.join(raw),pos
def encode(code):return '?' if code=='?' else chr(1024+int(code[1:]))
def pattern(query,unknown=False):
    return ''.join(('[^?\n]' if not unknown else '.') if code=='?' else ('['+encode(code)+'?]' if unknown else encode(code)) for code in query)
def find(pattern,s):
    return (m.start() for m in re.finditer('(?='+pattern+')',s))
def extent(span):
    if span[0][3]!=span[-1][3]:return 'across'
    return 'whole' if span[0][4]==0 and span[-1][4]==span[-1][5]-1 else 'part'
def starts(span):
    return span[0][4]==0 and span[0][3] in entry
def trialspace(span):
    inside=[str(i+1) for i,r in enumerate(span[:-1]) if trial[r[3],r[4]]!='none']
    return join(inside)
def describe(span):
    sc,n,k,w=span[0][:4];items=[s[6] for s in span]
    return dict(scan=sc,folio=folio(sc),row=n,kind=k,extent=extent(span),entry_start=int(starts(span)),trial_entry=int(span[0][3:5] in trial_starts),trial_cuts=trialspace(span),runs=join(dict.fromkeys(t[3] for t in span)),
                **render(items),reading_book=f'../../reading-book/index.html#{sc}/{items[0][0]}/{items[0][3]}',**src(sc))
def keep(j,w,ps):return ps[j][3]!=w
def summary(t,ps,w,query):
    m=len(query);valid=[j for j in find(pattern(query),t) if keep(j,w,ps)]
    groups=Counter(extent(ps[j:j+m]) for j in valid)
    return valid,dict(all_rows=len(valid),whole=groups['whole'],part=groups['part'],across=groups['across'],
                      plus_unresolved=sum(keep(j,w,ps) for j in find(pattern(query,True),t)))
# Counts for all masks. Record coordinates for every compatible line with >=4 fixed positions.
t,raw,ps=stream()
tf,rf,pf=stream(True)
assert len(ps)-len(lines)==sum(len(r[5]) for r in runs.values())
print('positions',len(ps)-len(lines),len(pf)-len(lines),'trial entry starts',len(entry),flush=True)
result=[];matches=[];byquery=defaultdict(list);diff=[];v22=[]
for w,q in sorted(qby.items()):
    items=runs[w][5]; seq=codes(items); m=len(seq); fixed=m-seq.count('?')
    valid,s=summary(t,ps,w,seq)
    fvalid,fs=summary(tf,pf,w,codes(compact(items)))
    strict=sum(all(code=='?' or not a[2] or a[2]==b[6][2] for code,a,b in zip(seq,items,ps[j:j+m])) for j in valid)
    use_tentative=sum(keep(j,w,ps) for j in find(pattern(codes(items,raw=True)),raw))
    result.append(dict(vessel=q['vessel'],site=q['site'],run=w,also=join(r['vessel'] for r in queries if r['run']==w and r!=q),fixed=fixed,length=m,**s,
                       tentative_used=use_tentative,known_tips_required=strict,G13_whole_total=len(fvalid),G13_whole_runs=fs['whole']))
    if fixed<4:continue
    for j in find(pattern(seq,True),t):
        if not keep(j,w,ps):continue
        span=ps[j:j+m]; observed='?' not in t[j:j+m]
        if observed:byquery[w].append(span)
        matches.append(dict(vessel=q['vessel'],query=w,query_fixed=fixed,target_fully_read=int(observed),**describe(span)))
    # One change only; preserve existing wildcards separately.
    if q['site']!='enclosed':continue
    for typ,choices in [('substitute',[(i,seq[:i]+('?',)+seq[i+1:]) for i,c in enumerate(seq) if c!='?']),
                        ('omit',[(i,seq[:i]+seq[i+1:]) for i in range(m)]),
                        ('extra',[(i,seq[:i]+('?',)+seq[i:]) for i in range(m+1)]),
                        ('reverse',[(0,seq[::-1])])]:
        for i,pat in choices:
            vals=[j for j in find(pattern(pat),t) if keep(j,w,ps)]
            wholehits=[j for j in vals if extent(ps[j:j+len(pat)])=='whole']
            diff.append(dict(vessel=q['vessel'],query=w,change=typ,position=i+1,pattern=join(pat),rows=len(vals),whole=len(wholehits),
                             whole_hits=join(ps[j][3] for j in wholehits)))
export('search',result); export('matches',matches);export('variation',diff)
# V22 sensitivity, including every classified opening and second sign, all G3 variants and crossed forms.
w=17513301
for ending in ['G75','G57']:
    for cup in ['G296','G87']:
        for penultimate in ['G64','G63']:
            tail=(cup,'G87','G54',penultimate,ending)
            for j in find(pattern(('?','?')+tail),t):
                if not keep(j,w,ps):continue
                span=ps[j:j+7]
                v22.append(dict(first=span[0][6][1],second=span[1][6][2] or span[1][6][1],**describe(span)))
export('V22',v22)
# Prefix and suffixes in fully determined windows, with position two replaced by each observed tall form.
tests=[]
for a,b,c,d,e in itertools.product(('G57','G75'),('G3','G3a','G3b','G3u','G3*','G4','G7','G6'),('G296','G87'),('G64','G63'),('G57','G75')):
    seq=(a,b,c,'G87','G54',d,e)
    vals=[r for r in v22 if r['first']==a and (r['second']==b or b=='G3*' and r['second'].startswith('G3')) and r['groups'].split()[2:]==list(seq)[2:]]
    tests.append(dict(groups=join(seq),total=len(vals),whole=sum(r['extent']=='whole' for r in vals),first_inks=join(r['ink'].split()[0] for r in vals)))
export('V22-options',tests)
# Hold out V22 and use independently selected large drawings.
top={f"F{int(r['small']):03d}":r for r in rows(A/'visualize-roots/top-five.tsv') if r['rank']=='1' and r['role']=='main'}
prior={vessel(r['canister']):r for r in rows(VC/'identification/rows.tsv')}
ext={int(r['run']):vessel(r['vessel']) for r in rows(VC/'identification/exterior.tsv') if r['run']}
other={int(r['run']):vessel(r['band']) for r in rows(VC/'identification/unassigned.tsv')}
first={}
for v,r in prior.items():
    seg=int(r['prose'].split('-')[0]);sc=int(r['scan'])
    first[v]=next(w for w in by_scan[sc] if runs[w][1]==seg)
stars={w for w in entry if 183<=int(wordlist[w]['scan'])<=205}
eligible={r['run'] for r in result if r['site']=='enclosed' and r['fixed']>=4}
def ftest(w):
    return [int(i[0][0]) for i in byquery[w]]
pred=[];matrix={};perms=Counter({0:1});sheets=defaultdict(list);contexts=[]
for v in prior:
    sc=vessels[v]['scan']
    if v!='V22':sheets[sc].append(v)
    for drawing in vessels[v]['drawings'].split():
        d=top.get(drawing)
        pred.append(dict(vessel=v,drawing=drawing,picture_lead=d and d['large'],part=d and d['part'],similarity=d and d['strength'],scan=d and d['large_scan'],target=d and d['plant'],
                         runs=join(inside[v]),eligible=join(w for w in inside[v] if w in eligible),hits=join(w for w in inside[v] if d and w in eligible and int(d['large_scan']) in ftest(w)),
                         role='discovery' if v=='V22' else 'test',**(src(int(d['large_scan'])) if d else dict(local_file='',yale=''))))
    for w in inside[v]:
        if w not in eligible:continue
        hits=byquery[w]
        contexts.append(dict(vessel=v,run=w,matches=len(hits),whole=sum(extent(h)=='whole' for h in hits),vessel_start=join(h[0][3] for h in hits if h[0][4]==0 and h[0][3] in first.values()),
                             trial_star_start=join(h[0][6][0] for h in hits if h[0][3:5] in trial_starts and 183<=h[0][0]<=205),star_start=join(h[0][3] for h in hits if h[0][4]==0 and h[0][3] in stars),star_whole=join(h[0][3] for h in hits if extent(h)=='whole' and 183<=h[0][0]<=205),
                             planned_baths=join(h[0][6][0] for h in hits if 137<=h[0][0]<=156),bath_whole=join(h[0][3] for h in hits if extent(h)=='whole' and 135<=h[0][0]<=154),
                             bath_whole_G75=join(h[0][3] for h in hits if extent(h)=='whole' and 135<=h[0][0]<=154 and w==17513301 and h[0][6][1]=='G75')))
for sc,vs in sheets.items():
    for v,w in itertools.product(vs,vs):
        matrix[v,w]=int(any(r['scan'] and int(r['scan']) in ftest(i) for i in inside[v] if i in eligible for r in pred if r['vessel']==w))
    c=Counter(sum(matrix[v,w] for v,w in zip(vs,order)) for order in itertools.permutations(vs))
    new=Counter()
    for x,n in perms.items():
        for y,m in c.items():new[x+y]+=n*m
    perms=new
export('predictions',pred);export('contexts',contexts)
export('pairings',(dict(inscription=v,drawings=w,hit=i) for (v,w),i in matrix.items()))
print('sets',sheets,'permutations',perms,'observed',sum(n for (v,w),n in matrix.items() if v==w),'star entries',len(stars),'eligible',len(eligible),'drawings',sum(bool(r['eligible']) and r['role']=='test' and bool(r['scan']) for r in pred))
def pstatus(w):
    seq=codes(runs[w][5])[:4]
    target=('G87','G3','G57','G63')
    if len(seq)<4:return 'short'
    if any(a!='?' and a!=b for a,b in zip(seq,target)):return 'conflict'
    return 'open' if '?' in seq else 'same'
pr=[]
for kind,sample in [('enclosed',{w:v for v in prior for w in inside[v]}),('exterior',ext),('unassigned',other),('passage',{w:v for v,w in first.items()})]:
    for w,v in sample.items():
        items=runs[w][5]
        pr.append(dict(vessel=v,site=kind,scan=wordlist[w]['scan'],folio=wordlist[w]['folio'],run=w,opening=pstatus(w),second_tip=items[1][2] if len(items)>1 else '',**render(items),**src(int(wordlist[w]['scan']))))
export('oil',pr)
for kind in ['enclosed','exterior','unassigned','passage']:
    print(kind,Counter(r['opening'] for r in pr if r['site']==kind),[(r['vessel'],r['run'],r['second_tip']) for r in pr if r['site']==kind and r['opening']=='same'])
# Exact within-scan assignment of observed matching prefixes in the four legible starts on f99 etc.
from math import comb
from fractions import Fraction
dist={0:Fraction(1)};observed=0
for sc in sheets:
    pool=[r for r in pr if int(r['scan'])==sc and r['site'] in ('enclosed','exterior') and len(r['ink'].split())>=4 and '?' not in r['groups'].split()[:4]]
    n=len(pool); s=sum(r['opening']=='same' for r in pool); k=sum(r['site']=='enclosed' for r in pool)
    observed+=sum(r['site']=='enclosed' and r['opening']=='same' for r in pool)
    temp=Counter()
    for i in range(k+1):
        for prev,p in dist.items():temp[i+prev]+=p*Fraction(comb(s,i)*comb(n-s,k-i),comb(n,k))
    dist=temp
    print(sc,n,k,s)
pval=sum(p for z,p in dist.items() if z>=observed)
print('prefix',observed,float(pval))
export('controls',[dict(test='retained drawing sets',observed=sum(n for (v,w),n in matrix.items() if v==w),outcome=k,weight=n,total=sum(perms.values())) for k,n in perms.items()]+
       [dict(test='opening at inside vs outside',observed=observed,outcome=k,weight=p.numerator,total=p.denominator) for k,p in dist.items()])
# Conditional V22: last six alone, initial fragment, and each placement of a single dropped or added position.
vseq=('G75','G3','G296','G87','G54','G64','G75')
fragments=[]
for size in range(3,8):
    for start in range(8-size):
        q=vseq[start:start+size]
        vals=list(find(pattern(q),t))
        fragments.append(dict(start=start+1,end=start+size,groups=join(q),total=len(vals),whole=sum(extent(ps[j:j+size])=='whole' for j in vals),
            whole_inks=join(ps[j][6][0] for j in vals if extent(ps[j:j+size])=='whole'),label_inks=join(ps[j][6][0] for j in vals if ps[j][2]=='label')))
export('V22-parts',fragments)
# Is any pair of enclosed inscriptions compatible, ignoring unknowns?
pairs=[]
for a,b in itertools.combinations(sorted(w for v in prior for w in inside[v]),2):
    if qby[a]['vessel']==qby[b]['vessel']:continue
    u,vv=codes(runs[a][5]),codes(runs[b][5])
    agree=[i+1 for i,(l,r) in enumerate(zip(u,vv)) if l==r and l!='?']
    disagree=[i+1 for i,(l,r) in enumerate(zip(u,vv)) if l!=r and '?' not in (l,r)]
    pairs.append(dict(left=a,right=b,equal_length=int(len(u)==len(vv)),agreed=join(agree),conflicts=join(disagree),compatible=int(not disagree and len(u)==len(vv))))
export('pairs',pairs)
print('max agrees equal length',max(len(r['agreed'].split()) for r in pairs if r['compatible']))
# Record all Yale sources, reusing local source metadata.
ys={int(r['order']):r for r in rows(A/'grounding/sources.tsv')}
def metadata():
    for sc in sorted(by_scan):
        d=yale[sc]
        y=ys.get(sc)
        assert (ROOT/d['file']).is_file()
        if y:assert y['sha256']==d['sha256']
        yield dict(scan=sc,folio=folio(sc),**src(sc),institution='Yale University Library, Beinecke MS 408',version=d['image_id'],retrieved=y['retrieved'] if y else 'unknown',sha256=d['sha256'])
export('sources',metadata())
inputs.add(D/'predictions.md')
# Earlier individual readers, including the tentative proposals and conflicts. Keep them out of the primary inventory.
readers={}
for batch in ('f99r-100v','f101v'):
    for r in rows(A/'parallel/review'/batch/'compare.tsv'):
        if int(r['run']) in qby:
            readers[int(r['ink'])]=r
export('reader-alternatives',readers.values())
large={int(r['scan']) for r in rows(A/'plant-label-index/herbal.csv')}
assert len(large)==126
# include only one occurrence of the whole arched pair at 180114005-6 and 175124002-3.
def alternate(items,key):
    pat=[]
    for i in items:
        if i[0] in (180114006,) or (i[0]==175124003 and key=='reader1'):continue
        r=readers.get(i[0])
        if r:
            alt=re.findall('G[0-9]+',r[key])
            if i[0]==175115002 and alt==['G87','G7']:alt=['G7'] # initial oval at 001
            pat.extend(alt or ['?'])
        else:pat.append(i[1])
    return tuple(pat)
sens=[];senshits=[]
def examine(w,policy,query):
    m=len(query)
    vals=[j for j in find(pattern(query),t) if keep(j,w,ps)]
    index=[j for j in vals if extent(ps[j:j+m])=='whole']
    draws={int(top[i]['large_scan']) for i in vessels[qby[w]['vessel']]['drawings'].split() if i in top}
    if w==18011401:draws={4,int(next(r['scan'] for r in rows(A/'plant-label-index/herbal.csv') if r['id']=='H072'))}
    relevant=[j for j in vals if ps[j][0] in draws]
    sens.append(dict(vessel=qby[w]['vessel'],run=w,policy=policy,pattern=join(query),total=len(vals),whole=len(index),large_scan_count=len({ps[j][0] for j in vals}&large),
                     large_whole_scan_count=len({ps[j][0] for j in index}&large),predicted=join(sorted(draws)),target_inks=join(ps[j][6][0] for j in relevant),
                     whole_target=join(ps[j][6][0] for j in relevant if extent(ps[j:j+m])=='whole')))
    for j in set((vals if w in (18011401,18011301) else index)+relevant):
        senshits.append(dict(vessel=qby[w]['vessel'],run=w,policy=policy,pattern=join(query),is_target=int(ps[j][0] in draws),**describe(ps[j:j+m])))
for w,q in sorted(qby.items()):
    if q['site']!='enclosed' or not any(i[0] in readers for i in runs[w][5]):continue
    for key in ('reader1','reader2'):
        examine(w,key,alternate(runs[w][5],key))
for z in [2,3,4]:
    examine(18011401,'open-'+str(z),('G64',)+('?',)*z+('G87','G5'))
for tail in ('G296','G63','G54'):
    for cup in ('G296','G87'):
        examine(18011301,'tall',('G87','G3',cup,tail,'G57','G63','G75'))
export('sensitivity',sens)
export('secondary-hits',sorted(senshits,key=lambda d:(d['run'],d['policy'],d['pattern'],d['scan'],d['ink'])))
# Correct the shared f99 opening for choosing any repeated four-position prefix.
def eligible4(r):return len(r['ink'].split())>=4 and '?' not in r['groups'].split()[:4] and r['site'] in ('enclosed','exterior')
pool4=[r for r in pr if eligible4(r)]
prefixes={tuple(r['groups'].split()[:4]) for r in pool4}
within=Counter()
for sc in (175,176,181):
    eligible_sc=[tuple(r['groups'].split()[:4]) for r in pool4 if int(r['scan'])==sc]
    choose=sum(int(r['scan'])==sc and r['site']=='enclosed' for r in pool4)
    within[sc]=list(itertools.combinations(eligible_sc,choose))
# Count every subset preserving the numbers of eligible enclosed starts on each scan.
multi=Counter()
for a in within[175]:
    for b in within[176]:
        for c in within[181]:
            multi[int(len(set(a+b+c))<len(a+b+c))]+=1
print('prefix alternatives',len(prefixes),'any repeated prefix',multi,'fraction',multi[1]/sum(multi.values()))
export('prefix-control',[dict(types=len(prefixes),matching_subsets=multi[1],all_subsets=sum(multi.values()),p=multi[1]/sum(multi.values()))])
inputs.add(D/'reader-prediction.md')
export('inputs',(dict(path='../../../'+str(p.relative_to(ROOT)),sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(inputs)))

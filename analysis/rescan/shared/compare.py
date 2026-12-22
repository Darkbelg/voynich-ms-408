from collections import defaultdict, Counter
from pathlib import Path
import csv, subprocess, sys, json, hashlib, io
from itertools import groupby
here=Path(__file__).resolve().parent
a=here.parents[1]
root=a.parent
def read(p):
    with open(p,encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f, delimiter=',' if p.suffix=='.csv' else '\t'))
def write(p,h,rows):
    with (here/p).open('w',newline='') as f:
        out=csv.writer(f,delimiter='\t',lineterminator='\n')
        out.writerow(h.split());out.writerows(rows)
atlas=a/'plant-label-index'
cur=a/'dictionary/10-review/visual/symbols/current'
index={int(r['order']):r for r in read(root/'index.csv')}
herbs=read(atlas/'herbal.csv')
H={r['folio'] for r in herbs}
I=set('f88r f88v f89r1 f89r2 f89v1 f89v2 f99r f99v f100r f100v f101r f101v2 f101v1 f102r1 f102r2 f102v2 f102v1'.split())
paneldata=defaultdict(list)
for r in read(root/'inventory/panels.csv'):
    n=int(r['scan'])
    if n==178 and r['panel']=='101r-R': continue
    paneldata[n].append('f'+r['panel'].replace('101r-L','101r'))
def folio(n,p):
    return paneldata[n][max(p-1,0)] if n in range(159,183) or 4<=n<=120 else 'scan%03d'%n
def section(f):return 'I' if f in I else 'H' if f in H else 'O'
raw=io.StringIO(subprocess.check_output(['node',str(here/'inventory.cjs')],text=True)) if len(sys.argv)==1 else open(sys.argv[1])
M=defaultdict(list)
for m in csv.reader(raw,delimiter='\t',quoting=csv.QUOTE_NONE):M[int(m[2])].append(m)
W={}
bySeg=defaultdict(list)
for r in read(cur/'words.tsv'):
    if r['register']!='leaf' or int(r['segment'])>=900:continue
    wid=int(r['word']);n=int(r['scan']);ms=M.get(wid,[])
    if not ms:
        assert r['status']!='comparable'
        continue
    ps={int(m[4]) for m in ms}
    if len(ps)>1:assert n in (130,131)
    p=int(ms[0][4]);f=folio(n,p)
    inks=[int(m[1]) for m in ms]
    if r['status']=='comparable':
        assert ' '.join(map(str,inks))==r['ink'],wid
        assert all(m[6]=='form' and m[12]=='0' and m[13]!='?' for m in ms),wid
    b=[list(map(int,m[14:])) for m in ms]
    box=tuple((min if j<2 else max)(k[j] for k in b) for j in range(4))
    flat=tuple(m[7]+(':'+m[8] if m[8] else '') for m in ms)
    fine=tuple((m[9] or q)+('/'+m[10] if m[10] else '') for m,q in zip(ms,flat))
    forms=tuple(m[13] for m in ms)
    ok=r['status']=='comparable'
    firm=ok and 'possible' not in r['before']+r['after']
    W[wid]=dict(w=wid,n=n,f=f,p=p,sec=section(f),seg=int(r['segment']),box=box,
                inks=inks,flat=flat,fine=fine,forms=forms,ok=ok,firm=firm,first=inks[0],before=r['before'],after=r['after'],status=r['status'],old=r['symbols'])
    bySeg[n,r['segment']].append(wid)
R=[r for r in W.values() if r['ok']]
print('scope',len(index),len(herbs),len(H),len(I),len(R),Counter(r['sec'] for r in R))
print('missing',(I|H)-set(r['f'] for r in R))
def groups(k='flat',rows=R):
    D={s:defaultdict(list) for s in 'IHO'}
    for r in rows:D[r['sec']][r[k]].append(r)
    return {s:dict(d) for s,d in D.items()}
def common(D):return D['I'].keys() & D['H'].keys()
def known(D,z):return D['I'].get(z,[])+D['H'].get(z,[])+D['O'].get(z,[])
def pairinfo(D):
    K=common(D)
    return [len(K),*(sum(len(D[s][k]) for k in K) for s in 'IH'),sum(len(known(D,k))==2 for k in K)]
B=groups()
F=groups('fine')
assert len(R)==37258 and len(I)==17 and len(H)==129
assert all(r['f'] in H|I for r in R if 159<=r['n']<=182)
assert pairinfo(B)==pairinfo(groups('old'))
assert len(known(B,W[701302]['flat']))==13 and not B['I'].get(W[701302]['flat'])
def hit(r,b):
    if not b:return False
    x,y,u,v=r['box']
    return b[0]<=(x+u)/2<=b[2] and b[1]<=(y+v)/2<=b[3]
def alone(r):return r['before']=='start' and r['after']=='end'
def txt(b):return ' '.join(map(str,b))
docs={r['id']:r for r in read(atlas/'fragment.csv')}
folioH={r['id']:r['folio'] for r in herbs}
target={r['id']:folioH[r['target']] for p in sorted(atlas.glob('visual_?.tsv')) for r in read(p)}
top=defaultdict(list)
for r in read(a/'visualize-roots/top-five.tsv'):
    if r['role']=='main':top[r['small']].append((int(r['rank']),folioH[r['large']]))
place={r['id']:r for p in sorted(atlas.glob('ink_?.tsv')) for r in read(p)}
caption={}
byScan=defaultdict(list)
for r in W.values():
    if r['sec']=='I':byScan[r['n']].append(r)
for i,d in docs.items():
    c=place[i]
    n=int(d['scan'])
    b=[int(x) for x in c['box'].split(',')] if ',' in c['box'] else []
    t=[r for r in byScan[n] if hit(r,b)]
    caption[i]=dict(runs=t,box=b,clear=c['confidence']=='clear')
def screen(k='flat',only=True,firm=False):
    candidates={}
    for i,c in caption.items():
        rr=[r for r in c['runs'] if not only or alone(r)]
        if len(rr)!=1 or not c['clear'] or not rr[0]['ok']:continue
        r=rr[0]
        if only=='strict' and len(c['runs'])!=1:continue
        candidates[i]=r
    D=groups(k)
    targets={i:[s for s in D['H'].get(r[k],[]) if not firm or s['firm']] for i,r in candidates.items() if not firm or r['firm']}
    return candidates,targets
# Four consecutive proposed groups. Keep unresolved A or B only if
# a difference is visible at a known position or the lengths differ.
def differs(a,b):
    return len(a)!=len(b) or any(x and y and x!=y for x,y in zip(a,b))
def frames(mode):
    rows=[]
    for segment in bySeg.values():
        for i in range(len(segment)-3):
            run=[W[w] for w in segment[i:i+4]]
            x,a,y,b=run
            if len({r['f'] for r in run})!=1: continue
            if not (x['ok'] and y['ok'] and x[mode]==y[mode] and differs(a[mode],b[mode])):continue
            if not all(r['ok'] or r['status']=='unresolved sign' for r in run):continue
            whole=all(r['ok'] for r in run)
            clear=all(r['after']=='clear' for r in run[:3])
            rows.append([mode,x['sec'],x['f'],x['n'],x['seg'],txt(r['w'] for r in run),x['first'],y['first'],int(whole),int(clear),txt(r['after'] for r in run[:3]),len(x[mode])])
    print('XAXB',mode,len(rows),Counter(r[1] for r in rows),Counter(r[1] for r in rows if r[8]),Counter(r[1] for r in rows if r[8] and r[9]))
    return rows
frame_rows=frames('flat')+frames('fine')
write('frames.tsv','mode section folio scan segment runs x1 x2 complete internal_gaps_clear gaps x_length',frame_rows)
for n in [2,3,4]:
    tuples=defaultdict(lambda:defaultdict(list))
    for segment in bySeg.values():
        for i in range(len(segment)-n+1):
            t=[W[w] for w in segment[i:i+n]]
            if any(not r['ok'] for r in t) or t[-1]['f']!=t[0]['f']:continue
            tuples[t[0]['sec']][tuple(r['flat'] for r in t)].append(t)
    keys=tuples['I'].keys() & tuples['H'].keys()
    print('n',n,len(keys),'f3r',[(z[0]['w'],tuples['I'][k][0][0]['w']) for k in keys for z in tuples['H'][k] if z[0]['f']=='f3r'])
    write(f'shared-{n}.tsv','n ingredient_runs herbal_runs f3r',[[n,' | '.join(txt(r['w'] for r in t) for t in tuples['I'][k]),' | '.join(txt(r['w'] for r in t) for t in tuples['H'][k]),int(any(t[0]['f']=='f3r' for t in tuples['H'][k]))] for k in sorted(keys)])
# Unbroken stretches within a segment, regardless of spacing. Keep open signs
# as hard breaks. No attempt to infer text order across the stalk.
def chains():
    for seg in bySeg.values():
        t=[]
        for w in seg:
            r=W[w]
            if t and t[0][2]['p']!=r['p']:
                yield t;t=[]
            for m,k in zip(M[w],r['flat']):
                if m[6]!='form' or m[12]=='1' or m[13]=='?':
                    if t:yield t
                    t=[]
                else:t.append((k,int(m[1]),r))
        if t:yield t
lines=list(chains())
def sequence(k):
    return [(t[j][1],t[j+len(k)-1][1]) for t in lines for j in range(len(t)-len(k)+1) if t[j][0]==k[0] and tuple(v[0] for v in t[j:j+len(k)])==k]
write('unspaced.tsv','probe_run first last',[[w,i,j] for w in (701302,701904,17810201,17811001,17511701,18111001) for i,j in sequence(W[w]['flat'])])
def stretch():
    lead=defaultdict(list)
    for t in lines:
        if t[0][2]['sec']=='I':
            for j in range(len(t)-6):lead[tuple(v[0] for v in t[j:j+7])].append((t,j))
    shared=[]
    for u in lines:
        if u[0][2]['sec']!='H':continue
        for i in range(len(u)-6):
            for t,j in lead.get(tuple(v[0] for v in u[i:i+7]),[]):
                if i*j and u[i-1][0]==t[j-1][0]:continue
                l=7
                while i+l<len(u) and j+l<len(t) and t[j+l][0]==u[i+l][0]:l+=1
                shared.append([l,u[i][2]['f'],u[i][1],u[i+l-1][1],t[j][2]['f'],t[j][1],t[j+l-1][1]])
    return sorted(shared, key=lambda v:-v[0])
ext=stretch()
print('long',ext[:5],'f3r',[t for t in ext if t[1]=='f3r'][:6])
write('stretches.tsv','positions plant first last ingredient other_first other_last',ext)
# Tables of comparable shared forms and sources.
for left in ['flat','fine']:
    for d in [0,1]:
        subset=[r for r in R if r['firm'] or not d]
        D=groups(left,subset)
        K=common(D)
        print('subset',left,d,'label #132',[(r['w'],r['f']) for r in D['H'].get(W[17810201][left],[])])
        print('f3r',len({r[left] for r in subset if r['f']=='f3r' and r[left] in K}))
print('isolated 81')
for firm in [True,False]:
    for key in ['flat','fine']:
        CC,TT=screen(key,'strict',firm)
        print(firm,key,len(CC),sum(bool(v) for v in TT.values()),[i for i in CC if any(z['f']=='f3r' for z in TT[i])])

# Grouping tests and incidence matrices
for r in R:
    r['free']=tuple('G3' if q=='G3a' else q for q in r['fine'])
    r['allG3']=tuple('G3' if q in ('G3a','G3b','G3u') else q for q in r['fine'])
modes=['flat','allG3','free','forms','fine']
def counts(k,firm):
    rr=[r for r in R if r['firm'] or not firm]
    d=groups(k,rr)
    hits=common(d)
    f3=[r for r in rr if r['f']=='f3r' and r[k] in hits]
    return [k,int(firm),*pairinfo(d),len({r[k] for r in f3}),len(f3),*[len({r['f'] for k0 in hits for r in d[s][k0]}) for s in 'IH']]
cnt=[counts(k,firm) for k in modes for firm in [False,True]]
print('summary',cnt)
write('sensitivity.tsv','key firm shared_types ingredient_hits plant_hits twice_within_filter f3r_types f3r_hits ingredient_panels plant_panels',cnt)
def url(r):
    return '../../parallel/index.html#%d/%d/%d'%(r['n'],r['p'],r['first'])
def unique(z):return list(dict.fromkeys(z))
def pretty(d,k):
    return txt(unique(r['f'] for r in d.get(k,[])))
def ids(d,k):return txt(r['w'] for r in d.get(k,[]))
def strict_labels(i):
    c=caption[i]
    n=int(docs[i]['scan'])
    def test(m):return hit({'box':tuple(map(int,m[14:]))},c['box'])
    return len({r['w'] for r in byScan[n] for m in M[r['w']] if test(m)})==1 and all(test(m) for m in M[c['runs'][0]['w']])
labels=[]
mains,targets=screen('flat','strict')
strictset={i for i in mains if strict_labels(i)}
print('strictset',len(strictset),[i for i in mains if i not in strictset])
tags=defaultdict(list)
for i,r in mains.items():tags[r['w']].append(i)
for i,c in caption.items():
    t=targets.get(i,[])
    labels.append([i,docs[i]['scan'],place[i]['confidence'],txt(c['box']),txt(r['w'] for r in c['runs']),mains[i]['w'] if i in mains else '',int(i in strictset),target[i],txt(unique(r['f'] for r in t)),txt(unique(r['f'] for r in t if r['firm'])),txt(r['w'] for r in t),txt(f for rank,f in sorted(top[i]))])
write('drawings.tsv','drawing scan placement label_box located_runs isolated_comparable_run strict_sign_centres earlier_visual_choice plant_matches firm_plant_matches matching_runs top_five_main_part',labels)
# All occurrences with stable links. Store G references for machine use.
def info(r):return [r['sec'],r['f'],r['n'],r['p'],r['seg'],r['w'],txt(r['inks']),txt(r['box']),r['before'],r['after'],txt(r['flat']),txt(r['fine']),txt(tags.get(r['w'],[])),url(r)]
K=sorted(common(B),key=lambda k:(len(known(B,k)),-len(k),k))
write('occurrences.tsv','form section folio scan panel segment run ink box before after pooled recorded isolated_drawings viewer',
    ([i,*info(r)] for i,k in enumerate(K,1) for r in known(B,k)))
write('shared.tsv','form codes ingredient_runs plant_runs other_runs times_in_book',
      ([i,txt(k),*(ids(B[s],k) for s in 'IHO'),len(known(B,k))] for i,k in enumerate(K,1)))
pages=unique(r['f'] for r in R if r['sec']!='O')
countsByPanel=[]
for page in pages:
    rr=[r for r in R if r['f']==page]
    r=rr[0]
    hitrows=[z for z in rr if z['flat'] in K]
    countsByPanel.append([page,r['n'],r['p'],r['sec'],len(rr),len(hitrows),len(set(z['flat'] for z in hitrows)),url(r)])
write('panels.tsv','folio scan panel section comparable_runs occurrences_shared distinct_shared link',countsByPanel)
ks={page:set(r['flat'] for r in R if r['f']==page) for page in pages}
write('panel-pairs.tsv','plant ingredient shared_types',[[h,i,len(ks[i]&ks[h])] for h in pages if h in H for i in pages if i in I])
# Avoid counting whole pages as a prediction for specific drawings.
saved=read(a/'visualize-roots/evidence/drawings.tsv')
hsets={}
def hset(name,firm=False):
    if (name,firm) not in hsets:hsets[name,firm]={z['flat'] for z in R if z['f']==name and (not firm or z['firm'])}
    return hsets[name,firm]
out=[]
for d in saved:
    row=[d['id'],d['folio'],d['part'],d['captions']]
    for firm in [False,True]:
        def shared_at(name,key):
            rr=[W[int(w)] for w in d[key].split() if int(w) in W]
            return {r['flat'] for r in rr if r['ok'] and (not firm or r['firm'])} & hset(name,firm)
        c=shared_at(d['folio'],'captions')
        v=shared_at(d['folio'],'block')
        other=[len(shared_at(z['folio'],'block')) for z in saved if z['part']==d['part']]
        row.extend([len(c),len(v),sum(other)/len(other),sum(len(shared_at(f,'block'))>=len(v) for f in H)])
    out.append(row)
write('saved.tsv','id plant part proposed_labels label_hits block_hits reassigned_block_mean at_least_as_many_of_129 firm_label_hits firm_block_hits reassigned_firm_mean at_least_as_many_firm',out)
print('saved',len(out),[sum(r[j] for r in out) for j in (5,6,9,10)])
print('main part top5',[(i,rank,f) for i in mains for rank,f in top[i] if f in {r['f'] for r in targets[i] if r['firm']}])
print('all part top5',[(row['small'],row['part'],row['rank'],row['plant']) for row in read(a/'visualize-roots/top-five.tsv') if row['plant'] in {z['f'] for z in targets.get(row['small'],[])} and row['small'] in {'132','140'}])
print('no gaps f3r x',[(u,v) for u,v in sequence(W[701302]['flat']) if u//1000000 in {161,162,163,164,175,176,177,178,179,180,181,182}])
print('X again',[(w[0],w[2],w[5]) for w in frame_rows if W[int(w[5].split()[0])]['flat']==W[701302]['flat']])
print('f3r assigned',len([r for r in R if r['f']=='f3r']))
print('label_counts',[(mode,len(C),sum(bool(v) for v in T.values()),sum(1 for i,v in T.items() if v and i in strictset)) for mode in ('strict',True,False) for firm in (True,False) for C,T in [screen('flat',mode,firm)]])

# Publish the complete matches using the same viewer and MS 408 Forms keys.
assert len(pages)==146 and len(K)==482 and len(mains)==81
assert all(B[s].get(k) for k in K for s in 'IH')
assert len([v for v in R if v['f']=='f3r' and v['flat'] in K])==67
assert len(set(tags))==81
assert len([v for v in targets.values() if v])==28
assert sum(any(q['firm'] for q in v) for v in targets.values())==18
assert len(strictset)==80
assert len([x for x in frame_rows if x[0]=='flat' and x[8]])==290
assert len([r for r in R if r['f']=='f3r'])==110
def fmt(r):
    return [r['f'],r['n'],r['p'],r['first'],int(r['firm']),','.join(tags.get(r['w'],[])),''.join(r['forms']),txt(r['fine']),r['w']]
# Represent grouped forms by individual assigned keys without tip modifiers.
base={r['code']:r['symbol'] for r in read(a/'parallel/groups.tsv')}
def render(r):
    return ''.join(t if c.startswith('G13:') else base[c] for t,c in zip(r['forms'],r['flat']))
records=[[render(B['I'][k][0]),[fmt(r) for r in known(B,k)]] for k in K]
# Retain the single isolated captions even where no full plant matches.
extra=[[i,fmt(r),target[i]] for i,r in mains.items()]
sourceRows=[[n,'../../..'+'/'+r['file'],r['yale_original_url'],r['sha256']] for n,r in index.items()]
write('sources.tsv','scan local original sha256 institution retrieved version',
    [[*x,'Yale University Library','original date unknown','ordinary colour TIFF '+index[x[0]]['image_id']] for x in sourceRows])
data=dict(words=records,labels=extra,pages=countsByPanel,sources=sourceRows)
(here/'data.js').write_text('const bookData='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n')

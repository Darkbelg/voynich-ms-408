"""Reproduce the two passage comparisons from the shared book. Stdlib only."""
from pathlib import Path
from collections import Counter, defaultdict, namedtuple
from itertools import groupby
import csv, json, math

OUT = Path(__file__).resolve().parent
A = OUT.parents[1]
CURRENT = A / 'dictionary/10-review/visual/symbols/current'
def tab(path):
    with open(path) as f:
        yield from csv.DictReader(f, delimiter='\t' if path.suffix=='.tsv' else ',')
def write(file, rows):
    with open(OUT/file,'w') as f:
        wr=csv.DictWriter(f, fieldnames=rows[0], delimiter='\t',lineterminator='\n')
        wr.writeheader()
        wr.writerows(rows)

sources = {int(r['order']):r for r in tab(A.parent/'index.csv')}
drawings = list(tab(A/'herbal-index/voynich.tsv'))
bot = Counter(int(i['scan']) for i in drawings if i['id'].startswith('H'))
pharm = sorted({int(i['scan']) for i in drawings if i['id'].startswith('F')})
layout = defaultdict(list)
for r in tab(A/'reading-book/layout/anchors.tsv'):
    if r['kind']=='line' and r['decision']=='end':
        layout[int(r['scan'])].append(int(r['row']))
# readings.js is the publication of inventory.cjs --mode parts with trial divisions.
# Reconcile every run with the locations in forms mode before searching.
book = json.loads((A/'reading-book/readings.js').read_text().removeprefix('const manuscript=').strip().rstrip(';'))
whole=defaultdict(list)
for r in tab(CURRENT/'locations.tsv'):
    if r['status'] in ['form','open']: whole[int(r['word'])].append(r)
words={int(r['word']):r['features'].split() for r in tab(CURRENT/'words.tsv') if r['features']}
fields='scan row kind run ink part aliases box precise pooled tentative div'
Mark=namedtuple('Mark',fields)
maps={mode:defaultdict(dict) for mode in ('whole','parts')}
for p in book['pages']:
    scan=p['scan']
    assert sources[scan]['file']==p['source']
    evidence=iter(p['evidence'])
    for n,k,ws in p['lines']:
        for mode in maps:
            maps[mode][scan][n,k]=[]
        for w,seg,bef,aft,j,ms in ws:
            forms = [r for r in whole[w] if r['ink'] not in words.get(w,[])]
            pos=0
            for r in forms:
                ink=int(r['ink'])
                pooled=r['code'] or '?'
                precise=r['variant'] or pooled
                length=1
                if pooled=='G13':
                    length=int(r['slants'])+2
                    pooled+='.'+r['slants']
                    precise=pooled+('/'+r['return_variant'] if r['return_variant'] else '')
                partmarks=ms[pos:pos+length]
                pos+=length
                assert len(partmarks)==length and all(m[0]==ink for m in partmarks)
                for m in partmarks:
                    a,code,v,part,t,box,*al=m
                    assert (pooled.startswith('G13') or t==int(r['tentative'])) and (al[0] if al else [])==list(map(int,r['aliases'].split())), (r,m)
                    div=next(evidence)[0]
                    maps['parts'][scan][n,k].append(Mark(scan,n,k,w,ink,part,r['aliases'],tuple(box),v or code,code,t,div))
                maps['whole'][scan][n,k].append(Mark(scan,n,k,w,ink,int(r['part'] or 0),r['aliases'],tuple(map(int,r['box'].split())),precise,pooled,int(r['tentative']),div))
            assert pos==len(ms)
    assert next(evidence,None) is None
del whole, book

def rows(scan,lo=1,hi=10000,kind='line'):
    return [v for (n,k),v in data[scan].items() if k==kind and lo<=n<=hi]
def key(m):
    if m.tentative and not loose: return '?'
    return m.pooled if loose else m.precise
def seq(ms): return tuple(map(key,ms))
def runs(block, trial=False):
    for line in block:
        if not trial:
            for _,g in groupby(line,key=lambda m:m.run):
                yield list(g)
        else:
            start=0
            for i,m in enumerate(line):
                if m.div!='none' or i==len(line)-1:
                    if m.div!='open' and (not start or line[start-1].div!='open'):
                        yield line[start:i+1]
                    start=i+1
def index(block,trial=False):
    out=defaultdict(list)
    for r in runs(block,trial):
        if '?' not in seq(r):out[seq(r)].append(r)
    return out
def span(m):
    x,y,r,b=zip(*(i.box for i in m))
    return ' '.join(map(str,(min(x),min(y),max(r),max(b))))
def note(ms):
    m=ms[0]
    return dict(scan=m.scan,folio=sources[m.scan]['yale_label'],row=m.row,kind=m.kind,
            runs=' '.join(map(str,dict.fromkeys(i.run for i in ms))),
            ink=' '.join(str(i.ink)+(f'.{i.part}' if i.part else '') for i in ms),aliases=' '.join(i.aliases for i in ms if i.aliases),
            box=span(ms),forms=' '.join(i.precise for i in ms),tentative=' '.join(str(i.ink) for i in ms if i.tentative),
            trial_after=' '.join(i.div for i in ms),local='../../../'+sources[m.scan]['file'],yale=sources[m.scan]['yale_original_url'],
            book=f'../../reading-book/index.html#{m.scan}/{m.ink}/{m.part}')
def score(block):
    count=Counter(m.pooled.split('.')[0] for line in block for m in line)
    n=sum(count.values())
    return n,{k:v/n for k,v in count.items()}
def distance(a,b):
    na,ca=a
    nb,cb=b
    return abs(math.log(na/nb))+sum(abs(ca.get(c,0)-cb.get(c,0)) for c in ca.keys()|cb.keys())
def starts(block):
    d=defaultdict(list)
    offset=0
    for line in block:
        s=seq(line)
        for i,k in enumerate(s):
            if k!='?':d[k].append((s,i,line,offset+i))
        offset+=len(line)
    return d

# Enumerate maximal diagonal matches. A single block may contain several baseline fragments.
def align(x,y):
    matches=[]
    for c,xx in x.items():
        for xs,i,line,a in xx:
            for ys,j,other,b in y.get(c,[]):
                if i and j and xs[i-1]==ys[j-1]!='?':continue
                l=1
                while i+l<len(xs) and j+l<len(ys) and xs[i+l]==ys[j+l]!='?':l+=1
                if l>=2: matches.append((l,a,b,line[i:i+l],other[j:j+l]))
    return sorted(matches,key=lambda r:-r[0])

# A flank may end or start inside a maximal match. Reject subpieces of
# a single shared diagonal, and require two *different* strings.
def frame(matches):
    for n in range(matches[0][0] if matches else 1,1,-1):
        cand=[]
        for mid,(l,a,b,u,v) in enumerate(matches):
            if l<n:break
            for i in range(l-n+1):cand.append((a+i,b+i,mid,u[i:i+n],v[i:i+n]))
        cand.sort(key=lambda t:(t[0],t[1]))
        for i,(a,b,mid,u,v) in enumerate(cand):
            for c,d,mid2,z,w in cand[i+1:]:
                if c-a>45+n:break
                if c-a>=3+n and 3<=d-b-n<=45 and mid!=mid2 and seq(z)!=seq(u):
                    return n,[u,v,z,w],(c-a-n,d-b-n)
    return 0,[],()

def blocks():
    out={}
    for s in pharm:
        if s==179:continue
        lo=1
        for hi in sorted(layout[s]):
            g=rows(s,lo,hi)
            if s==180 and lo<=10:
                g=[line for n in range(lo,hi+1) for t in (179,180) for line in rows(t,n,n)]
            if g:out[f'{s}.{lo}-{hi}']=g
            lo=hi+1
    return out
def compare(name,source,targets,pool,verb):
    x=starts(source)
    controls={p:score(g) for p,g in pool.items() if g}
    for target,g in targets.items():
        if not g:continue
        priority=sorted(controls,key=lambda p:distance(controls[p],score(g)))[:20]
        for rank,other in enumerate([target]+priority):
            block=g if rank==0 else pool[other]
            hits=align(x,starts(block))
            best=hits[0][0] if hits else 0
            strength=0
            if verb:
                strength,parts,gaps=frame(hits)
                if rank==0:
                    for part,side in zip(parts,['A1','B1','A2','B2']):
                        found.append(dict(mode=label,test=name,target=target,check=f'frame {side} gaps {gaps}',**note(part)))
            if rank==0:
                for l,a,b,u,v in hits:
                    if l!=best:break
                    for part,side in [(u,'A'),(v,'B')]:
                        found.append(dict(mode=label,test=name,target=target,check='longest '+side,**note(part)))
            results.append(dict(mode=label,test=name,target=target,comparison=other,rank=rank,
                size=score(block)[0],longest=best,frame=strength if verb else ''))
        sub=results[-len(priority)-1:]
        print(label,name,target,sub[0]['size'], 'max',sub[0]['longest'],sum(r['longest']>=sub[0]['longest'] for r in sub[1:]),'frame',sub[0]['frame'],sum(r['frame']>=sub[0]['frame'] for r in sub[1:]) if verb else '',len(priority))

results=[]; found=[]; overlaps=[]
for mode,data in maps.items():
    for loose in (False,True):
        label=mode+('-pooled' if loose else '-precise')
        h=rows(50)
        B={'86.all':rows(86),'86.1-5':rows(86,1,5),'86.6-9':rows(86,6,9),'86.10-16':rows(86,10,16)}
        herbal={str(s):rows(s) for s,c in bot.items() if c==1 and s not in (50,86,102) and s not in pharm}
        compare('plantain',h,B,herbal,False)
        for trial in (False,True):
            sx=index(h,trial)
            xx=index(B['86.all'],trial)
            cx=index(rows(102),trial)
            for s,lst in sx.items():
                if s not in xx and len(lst)<2:continue
                captures=sum(1 for g in herbal.values() if s in index(g,trial))
                overlaps.append(dict(mode=label,division='trial' if trial else 'indexed',pattern=' '.join(s),
                    plantain=len(lst),bistort_page=len(xx[s]),comfrey=len(cx[s]),controls=captures,eligible=len(herbal)))
                if not loose:
                    for hit in lst+xx[s]+cx[s]:
                        found.append(dict(mode=label,test='plantain',target='86.all',check='trial' if trial else 'indexed',**note(hit)))
        P=blocks()
        C=P['182.1-8']
        Mint={k:v for k,v in P.items() if k in ['180.1-3','180.4-10']}
        for k,g in list(Mint.items()):Mint[k+'R']=[l for l in g if l[0].scan==180]
        pool={k:v for k,v in P.items() if not k.startswith(('180.','182.'))}
        compare('cyclamen',C,Mint,pool,True)
        compare('other row',P['182.9-14'],{k:v for k,v in Mint.items() if not k.endswith('R')},pool,True)
write('matches.tsv',found)
write('overlap.tsv',overlaps)
write('controls.tsv',results)

# Pursue the repeated item, including weak alternatives. Counts are by line,
# never allowing an extra position before/after an already exact copy to
# inflate the total of near matches. Same-start hits of different lengths
# or different analyses are retained in the data.
def whole_trial(line,i,j):
    return (not i or line[i-1].div in ('space','end','sentence')) and (j==len(line) or line[j-1].div in ('space','end','sentence')) and all(m.div=='none' for m in line[i:j-1])
def whole_index(line,i,j):
    return (not i or line[i-1].run!=line[i].run) and (j==len(line) or line[j-1].run!=line[j].run) and line[i].run==line[j-1].run

def nears(P,S):
    if len(S)==len(P):
        dif=[i+1 for i,(p,s) in enumerate(zip(P,S)) if p!=s and p!='?']
        if not dif:return 'exact' if '?' not in P and '?' not in S else 'open'
        if len(dif)==1:return f'change {dif[0]}'
    elif len(S)==len(P)-1:
        for i in range(len(P)):
            if all(a==b or a=='?' for a,b in zip(P[:i]+P[i+1:],S)):return f'omitted {i+1}'
    elif len(S)==len(P)+1:
        for i in range(len(S)):
            if all(a==b or a=='?' for a,b in zip(P,S[:i]+S[i+1:])):return f'added {i+1}'
    return ''
def context(line,i,j):
    before=seq(line[max(0,i-3):i])
    after=seq(line[j:j+3])
    return dict(indexed=int(whole_index(line,i,j)),trial=int(whole_trial(line,i,j)),
                previous=' '.join(before),following=' '.join(after),
                gap_left=line[i].box[0]-line[i-1].box[2] if i else '',
                gap_right=line[j].box[0]-line[j-1].box[2] if j<len(line) else '')
data=maps['whole']
loose=False
pattern=seq(data[50][3,'line'][next(i for i,m in enumerate(data[50][3,'line']) if m.ink==50003020):][:4])
assert pattern==('G64','G5','G296','G75')
exact=[]; near=[]; probe=[]; summaries=[]
for scan,groups in data.items():
    totals=Counter()
    for (n,k),line in groups.items():
        s=seq(line)
        for i in range(len(line)):
            for size in (3,4,5):
                if i+size>len(line):continue
                t=s[i:i+size]
                if not any(z in ('G64','G5') for z in t):continue
                case=nears(pattern,t)
                if not case:continue
                if size==3 and ((i>0 and s[i-1:i+3]==pattern) or s[i:i+4]==pattern):continue
                if size==5 and (t[:4]==pattern or t[1:]==pattern):continue
                row=dict(case=case,**context(line,i,i+size),**note(line[i:i+size]))
                if case=='exact':
                    exact.append(row)
                    totals['whole']+=row['indexed']
                    totals['trial']+=row['trial']
                    totals['any']+=1
                else:
                    near.append(row)
                    if row['indexed']:totals['near']+=1
    summaries.append(dict(scan=scan,folio=sources[scan]['yale_label'],large=bot[scan],ingredient=int(scan in pharm),
                        size=sum(len(line) for (n,k),line in groups.items() if k=='line'),
                        indexed=totals['whole'],trial=totals['trial'],continuous=totals['any'],near_indexed=totals['near']))
write('candidate.tsv',exact)
write('variants.tsv',near)
write('distribution.tsv',summaries)
print('candidate full',len(exact),len(near))

# Test all expected openings (including the faded one), the two F237
# inscription alternatives, and the longer ingredient parallels.
for mode,data in maps.items():
    for loose in (False,True):
        label=mode+('-pooled' if loose else '-precise')
        probes={}
        for name,ln in [('25v',rows(50)[0]),('43v-1',rows(86)[0]),('43v-6',rows(86)[5]),('43v-10',rows(86)[9]),
                        ('F237-left',rows(182,103,103,'label')[0]),('F237-right',rows(182,104,104,'label')[0])]:
            probes[name]=next(runs([ln]))
        for name,s,n,a,b in [('frame1',182,1,182001030,182001036),('frame2',182,3,182003005,182003011),
                ('long1',182,2,182002012,182002020),('long2',182,3,182003005,182003013)]:
            probes[name]=[m for m in data[s][n,'line'] if a<=m.ink<=b]
        for name,pr in probes.items():
            src=seq(pr)
            for s,groups in data.items():
                for (n,k),line in groups.items():
                    target=seq(line)
                    for i in range(len(line)-len(src)+1):
                        t=target[i:i+len(src)]
                        if not (t==src or ('?' in src and all(x==y or x=='?' for x,y in zip(src,t)))):continue
                        hit=line[i:i+len(src)]
                        probe.append(dict(mode=label,test=name,**context(line,i,i+len(src)),**note(hit)))
write('probes.tsv',probe)

# Compare the same ending with and without the first position, then
# compare other endings. Keep row starts as observed edges, not sentences.
data=maps['whole']
loose=False
counts=defaultdict(Counter)
catalogue=[]
for s,lines in data.items():
    for (n,k),line in lines.items():
        if k!='line': continue
        for word in runs([line]):
            t=seq(word)
            if '?' in t: continue
            begin=word[0] is line[0]
            keyname='start' if begin else 'internal'
            suffix=t[1:] if t[0]=='G64' else t
            if len(suffix)!=3:continue
            for group in ('all','target' if suffix==pattern[1:] else 'other'):
                for section in ['all', 'herbal' if s in bot else 'nonherbal']:
                    for prefix in ['G64' if t[0]=='G64' else 'no_prefix']:
                        counts[group,section,prefix][keyname]+=1
            if suffix==pattern[1:]:
                catalogue.append(dict(position=keyname,prefix=int(t[0]=='G64'),**note(word)))
position=[dict(ending=g,section=s,prefix=p,start=c['start'],internal=c['internal']) for (g,s,p),c in counts.items()]
write('position.tsv',position)
write('ending.tsv',catalogue)

# How often does a similarly sized, unrelated page pair reproduce the same
# outcome? Select neighbours of BOTH target pages independently of pattern
# matches. Re-run the discovery rule for each directed pair of neighbours,
# allowing any recurring 3+ position run as successful. Use one fixed
# prevalence cap computed across the same panel of botanical pages.
herbal={s:rows(s) for s,c in bot.items() if c==1 and s not in (50,86,102) and s not in pharm and rows(s)}
pair_index={s:index(g) for s,g in herbal.items()}
pair_index.update({s:index(rows(s)) for s in (50,86,102)})
pop=Counter(t for x in pair_index.values() for t in x)
neighbors={s:sorted(herbal,key=lambda p:distance(score(herbal[p]),score(rows(s))))[:20] for s in (50,86)}
out=[]
for a,b in [(50,86)]+[(a,b) for a in neighbors[50] for b in neighbors[86] if a!=b]:
    chosen=[t for t,lst in pair_index[a].items() if len(lst)>=2 and len(t)>=3]
    eligible=[t for t in chosen if pop[t]<=pop[pattern]]
    hits=[t for t in eligible if t in pair_index[b]]
    out.append(dict(first=a,second=b,repeat=len(chosen),rare=len(eligible),matches=len(hits),
                    rare_hits=' | '.join(' '.join(t) for t in hits)))
write('directed.tsv',out)
print('target, background prevalence, matched positives / pairs, eligible pairs',out[0],pop[pattern],sum(r['matches']>0 for r in out[1:]),len(out)-1,sum(r['rare']>0 for r in out[1:]))

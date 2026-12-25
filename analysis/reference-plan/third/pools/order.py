"""Exploratory screen following the six matches on f80r. No fresh visual decisions."""
from test import *
import hashlib
root=D.parents[3]
allwords={int(r['word']):r for r in c.rows(c.VIS/'words.tsv') if 135<=int(r['scan'])<=154}
sources=[dict(r,file='../../../../'+r['file']) for r in c.rows(root/'analysis/dictionary/10-review/corpus/sources.csv') if int(r['order']) in (145,152,153)]
for r in sources:
    file=D/r['file']
    if file.exists(): assert hashlib.sha256(file.read_bytes()).hexdigest()==r['sha256']
    r['local']='verified' if file.exists() else 'not extracted - used book only'
write('sources',sources)
ordered=sorted((g for a,g in labels[145]),key=lambda g:g[0].word)
assert len(ordered)==10
names={form(g):j for j,g in enumerate(ordered,1)}
def firm(g):
    return 'possible' not in [allwords[g[0].word]['before'],allwords[g[-1].word]['after']]
def detail(g):
    return dict(segment=g[0].seg,before=allwords[g[0].word]['before'],after=allwords[g[-1].word]['after'],**item(g))
G=[g for g in c.units(text[145])]
assert len(text[145])==43
marks=[];change=[]
for mode in ('index','trial','clear','allow_initial','all_positions'):
    seq=[];last=-1
    for l in text[145]:
        if mode=='all_positions':
            units=(l[i:i+n] for i in range(len(l)) for n in range(4,9) if i+n<=len(l))
        else:
            units=c.units([l],'trial' if mode=='trial' else 'index')
        for g in units:
            f=form(g)
            if mode=='allow_initial' and f[:1]==('G1',):f=f[1:]
            if f not in names or (mode=='clear' and not firm(g)):continue
            i=names[f];seq.append(i)
            n=next(j for j,u in enumerate(G) if u[0].word==g[0].word)
            marks.append(dict(mode=mode,caption=i,caption_ink=c.addr(ordered[i-1]),caption_box=c.boxes(ordered[i-1]),
                    run_number=n+1,intervening=n-last-1 if last!=-1 else '',indexed_run=int(c.addr(g)==c.addr(G[n])),
                    **detail(g)))
            last=n
    change.append(dict(mode=mode,count=len(seq),sequence=ids(seq)))
write('readings',marks)
write('changes',change)
# Compare same ten captions with any page. Continue with all agreed caption sets.
orders=[]
db={s:[g for g in c.units(text[s]) if form(g)] for s in S}
for s,t in product(S,S):
    src=sorted((g for a,g in labels[s]),key=lambda g:g[0].word)
    seq={form(g):j for j,g in reversed(list(enumerate(src,1)))}
    hits=[seq[form(g)] for g in db[t] if form(g) in seq]
    def periodic(v):
        return len(v)%2==0 and len(v)>=6 and v[:len(v)//2]==v[len(v)//2:] and len(set(v))*2==len(v)
    pn=periodic(hits)
    orders.append(dict(source=s,target=t,distinct_captions=len(seq),matched=len(set(hits)),count=len(hits),sequence=ids(hits),
                     repeated_block=int(pn),ordered=int(pn and (hits[:len(hits)//2] in [sorted(set(hits)),sorted(set(hits),reverse=True)]))))
write('orders',orders)
# Require one occurrence per half. Positions of all other runs fixed.
# These are comparisons to outside triples, not a significance test.
freq=[];outcome=[]
allpos=defaultdict(list)
for j,g in enumerate(G):
    if form(g):allpos[form(g)].append((j,g[0].seg))
for both in (True,False):
    for start in ('any','ring','ring_and_shafts'):
        pairs=defaultdict(list)
        for f,places in allpos.items():
            if len(places)!=2 or (both and not places[0][1]<=23<places[1][1]): continue
            if (start=='ring' and f[0]!='G87') or (start=='ring_and_shafts' and f[:2]!=('G87','G3')):continue
            pairs[len(f)].append(f)
        for lengths in [(4,4,5),(0,0,0)]:
            if lengths[0]: triples=((a,b,d) for a,b in combinations(pairs[4],2) for d in pairs[5])
            else: triples=combinations([f for k,v in pairs.items() if k>=3 for f in v],3)
            total=again=end=0
            for tri in triples:
                slots=sorted((j,f) for f in tri for j,k in allpos[f])
                v=[f for j,f in slots]
                repeat=v[:3]==v[3:]
                total+=1;again+=repeat
                same_lengths=repeat and list(map(len,v[:3]))==[4,4,5]
                end+=same_lengths
                if repeat and lengths[0] and start=='any':
                    freq.append(dict(one_per_block=int(both),order=ids(len(f) for f in v[:3]),
                        examples=' | '.join(c.addr(G[j]) for j,f in slots),actual=int(set(names.get(f,0) for f in tri)=={9,7,3})))
            outcome.append(dict(one_per_block=int(both),start=start,lengths='4 4 5' if lengths[0] else 'all >= 3',
                    four=len(pairs[4]),five=len(pairs[5]),triples=total,repeated_order=again,repeated_445=end))
write('triples',freq)
write('controls',outcome)
# Follow-up. Where else do 8+ positions recur anywhere on one prose line?
# Cover all lengths in the same scan for inspection and f84r transfer.
rawhits=[]; long=[]; cross=[]
for pool in (False,True):
    codes=defaultdict(list)
    for a,g in incl: codes[form(g,pool)].append(g[0].word)
    hits=Counter()
    for s in S:
        for l in text[s]:
            for i,m in enumerate(l):
                for n in range(3,min(1+len(l)-i,11)):
                    g=l[i:i+n]
                    f=form(g,pool)
                    if f not in codes:continue
                    for w in codes[f]:
                        hits[w,s]+=1
                        if n>=8 or (s in (145,153) and 14510101<=w<=14511001):
                            rawhits.append(dict(scan_source=w//100000,pool=int(pool),run=w,length=n,
                                      prefix=l[i-1].strict if i else '',suffix=l[i+n].strict if i+n<len(l) else '',
                                      whole_run=int(g[0].before and g[-1].after and g[0].word==g[-1].word),
                                      **detail(g)))
    for a,g in incl:
        w=g[0].word;s=g[0].scan
        long.append(dict(scan_source=s,pool=int(pool),run=w,length=len(g),own=hits[w,s],all=sum(hits[w,t] for t in S),
                         targets=ids(t for t in S if hits[w,t]),**item(g)))
    for n in (3,4,5,6,7,8):
        for leave in (0,5):
            sets=[ss for i,ss in enumerate(sheets,1) if i!=leave]
            keys={s:[g[0].word for a,g in labels[s] if len(g)>=n] for ss in sets for s in ss}
            z=[sum(hits[w,t]>0 for a,b in zip(sets,dest) for s,t in zip(a,b) for w in keys[s]) for dest in permutations(sets)]
            cross.append(dict(pool=int(pool),minimum=n,omit=leave,captions=sum(map(len,keys.values())),observed=z[0],
                         average=round(sum(z)/len(z),3),atleast=sum(j>=z[0] for j in z),all=len(z)))
write('spans',rawhits)
write('by_caption',long)
write('lengths',cross)
# Broader comparison, excluding f102 and later starred tests. No label assignments outside pool pages.
probe=next(form(g) for a,g in incl if g[0].word==15210301)
other=[]
for s in range(3,180):
    for l in book[s]:
        for i in range(len(l)-len(probe)+1):
            g=l[i:i+len(probe)]
            if form(g,True)==probe:
                other.append(dict(whole=int(g[0].before and g[-1].after and g[0].word==g[-1].word),
                                  strict=int(form(g)==probe),kind=g[0].kind,**item(g)))
write('other',other)

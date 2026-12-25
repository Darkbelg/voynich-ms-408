"""One/two cup contrast across openings. No target size or ink IDs used by the predictor."""
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
from statistics import mean
from random import Random
from hashlib import sha256
import sys
out = Path(__file__).resolve().parent
sys.path.insert(0,str(out.parents[1]/'fourth/full'))
import find as book
c = book.c
setaside={book.block[s] for s in (124,138,193)}
partial={128,129,130,132,156,164,165,171,179,181}
shapes={}
for tri,k,loop in product((0,1),(1,2),(0,1)):
    shape=('G1',)*tri+('G87','G3')+('G296',)*k+('G64',)*loop+('G75',)
    shapes[shape]=(tri,k,loop)

def context(L,R):
    return [(side,n,g[-n:] if side=='L' else g[:n or None])
            for side,g in [('L',L),('R',R)] for n in (1,2,0)]

def catalog(mode):
    for s,lines in book.book.items():
        if s not in book.block or s in partial: continue
        for line in lines:
            if not line or line[0].kind!='line': continue
            runs=list(c.units([line],mode))
            for i,(l,m,r) in enumerate(zip(runs,runs[1:],runs[2:]),1):
                seq=c.seq(m,False)
                if seq not in shapes: continue
                x=l,m,r
                if len({v.seg for v in l+m+r})!=1 or not all(v.certain for v in l+m+r): continue
                if mode=='index' and not (l[0].before and r[-1].after): continue
                tri,k,loop=shapes[seq]
                L,R=c.seq(l,False),c.seq(r,False)
                echo=any(('G3','G296') in zip(g,g[1:]) for g in (L,R))
                yield dict(mode=mode, start=m[0].ink, tri=tri, cups=k, loop=loop, tip=m[tri+1].strict,
                           block=book.block[s], excluded=int(book.block[s] in setaside), echo=int(echo),
                           run=i+1,runs=len(runs),third=int(3*(i+.5)/len(runs)),**book.site(x),
                           aliases=' '.join(str(v.aliases) for v in l+m+r if v.aliases),features=context(L,R))

def train(data,key):
    # Each informative scan contributes one contrast irrespective of sample size.
    pages=defaultdict(list)
    for t in data: pages[t['scan']].append(t)
    delta={}
    for s,page in pages.items():
        low,high=(1,2) if key=='cups' else (0,1)
        a=[t for t in page if t[key]==low]
        b=[t for t in page if t[key]==high]
        if not a or not b: continue
        score=Counter()
        for level,sign in [(a,-1),(b,1)]:
            for t in level:
                for f in t['features']: score[f]+=sign/len(level)
            score['position']+=sign*mean((t['run']-.5)/t['runs'] for t in level)
        delta[s]=score
    return delta

def predict(delta,data,key):
    for t in data:
        pool=[d for s,d in delta.items() if book.block[s]!=t['block']]
        if not pool: continue
        scores=[sum(d[f] for d in pool)/len(pool) for f in t['features']]
        position=mean(d['position'] for d in pool)*(t['run']-.5)/t['runs']
        yield dict(start=t['start'],scan=t['scan'],line=t['row'],tip=t['tip'],third=t['third'],
                   high=int(t[key]==(2 if key=='cups' else 1)), train_scans=len(pool),
                   both=round(sum(scores),10),left=round(sum(scores[:3]),10),
                   right=round(sum(scores[3:]),10),position=round(position,10))

def matched(data,tight):
    groups=defaultdict(list)
    for i,t in enumerate(data):
        groups[t['scan'],t['tip'],t['third'] if tight else None].append(i)
    pairs=defaultdict(list)
    for (s,_,_),g in groups.items():
        for i,j in product(g,g):
            if data[i]['high']<data[j]['high'] and data[i]['line']!=data[j]['line']:
                pairs[s].append((i,j))
    return groups,pairs

def stats(pairs,values):
    total=Counter()
    for s,pp in pairs.items():
        outcomes=Counter((values[i]<values[j])-(values[i]>values[j]) for i,j in pp)
        total.update(outcomes)
        yield s,len(pp),outcomes[1],outcomes[0],outcomes[-1],(outcomes[1]+outcomes[0]*.5)/len(pp)

def shuffle(values,groups,pairs):
    rng=Random(20261224)
    order=values[:]
    for _ in range(999):
        for g in groups.values():
            v=[values[i] for i in g]
            rng.shuffle(v)
            for i,val in zip(g,v): order[i]=val
        yield mean(r[-1] for r in stats(pairs,order))

summary=[]; records=[]; pages=[]; pairs=[]; permutations=[]
def test(name,source,targets,key='cups'):
    lookup={t['start']:t for t in targets}
    delta=train(source,key)
    z=list(predict(delta,targets,key))
    records.extend(dict(test=name,**t) for t in z)
    for tight in [False,True]:
        g,pp=matched(z,tight)
        for s,ids in pp.items():
            for i,j in ids:
                edges=[lookup[t['start']]['edges'].split()[1:3] for t in (z[i],z[j])]
                pairs.append(dict(test=name,matched_third=int(tight),scan=s,low=z[i]['start'],high=z[j]['start'],
                                  tip=z[i]['tip'],both_clear=int(all(b==['clear','clear'] for b in edges))))
        for model in ['both','left','right','position']:
            v=[t[model] for t in z]
            scores=list(stats(pp,v))
            for s,n,w,d,l,a in scores:
                pages.append(dict(test=name,matched_third=int(tight),model=model,scan=s,pairs=n,
                                  wins=w,tied=d,lost=l,credit=round(a,6)))
            if name=='triangle_to_ring' and model=='both' and scores:
                ref=list(shuffle(v,g,pp))
                permutations.extend(dict(matched_third=int(tight),shuffle=i,credit=round(a,8))
                                    for i,a in enumerate(ref,1))
            else: ref=[]
            for section,include in [('all',lambda s:True),('pools',lambda s:135<=s<=154),
                                    ('stars',lambda s:s in (115,116) or 183<=s<=205)]:
                subset=[r for r in scores if include(r[0])]
                credit=mean(r[-1] for r in subset) if subset else None
                compare=ref if section=='all' else []
                summary.append(dict(test=name,matched_third=int(tight),model=model,section=section,
                   train_n=len(source),train_both_scans=len(delta),targets=sum(include(t['scan']) for t in z),
                   paired_targets=len({i for s in pp if include(s) for p in pp[s] for i in p}),
                   scans=len(subset),pairs=sum(r[1] for r in subset),
                   wins=sum(r[2] for r in subset),ties=sum(r[3] for r in subset),losses=sum(r[4] for r in subset),
                   scans_above=sum(r[-1]>.5 for r in subset),
                   credit=round(credit,6) if subset else '',
                   null_mean=round(mean(compare),6) if compare else '',
                   null95=round(sorted(compare)[949],6) if compare else '',
                   null_ge=sum(x>=credit-1e-12 for x in compare) if compare else ''))

def select(data,tri=None,loop=1,cups=None,echo=False,illustrate=False):
    return [t for t in data if t['excluded']==illustrate and (echo or not t['echo']) and t['loop']==loop
            and (tri is None or t['tri']==tri) and (cups is None or t['cups']==cups)]
bookdata=list(catalog('index'))
trial=list(catalog('trial'))
triangle=select(bookdata,1)
ring=select(bookdata,0)
test('triangle_to_ring',triangle,ring)
test('reverse',ring,triangle)
test('ring_to_ring',ring,ring)
test('no_lobes',triangle,select(bookdata,0,loop=0))
test('with_echoes',select(bookdata,1,echo=True),select(bookdata,0,echo=True))
test('trial',select(trial,1),select(trial,0))
test('restore_triangle',select(bookdata,cups=1),select(bookdata,cups=2),'tri')
illustrations=list(predict(train(triangle,'cups'),select(bookdata,0,echo=True,illustrate=True),'cups'))
byid={r['start']:r for r in bookdata}
for r in illustrations:
    t=byid[r['start']]
    r.update(echo=t['echo'],ink=t['ink'],boxes=t['boxes'])
sites=[{k:v for k,v in t.items() if k!='features'} for t in bookdata+trial]
for name,data in [('sites',sites),('predictions',records),('matched',pairs),('pages',pages),('summary',summary),
                  ('shuffles',permutations),('examples',illustrations),
                  ('sources',[book.sources[s] for s in (138,140,143,183,193)])]:
    c.save(out/(name+'.tsv'),data)
# Relate all retained plain openings to the previous run extraction.
fifth={r['ink'] for r in c.rows(out.parents[1]/'fifth/ordinary.tsv') if r['before']=='G87' and
       r['after']=='G64 G75' and r['cups'] in ('1','2')}
assert len(fifth)==438
assert all(t['ink'].split(' | ')[1] in fifth for t in select(bookdata,0,echo=True))

# Post-score illustration. Repeat neighbours exactly, including recorded variants.
witnesses=[]
for rows in (bookdata,trial):
    for tri in (0,1):
        pool=defaultdict(list)
        for t in select(rows,tri,echo=True):
            left,_,right=t['strict'].split(' | ')
            pool[left,t['tip'],right].append(t)
        for (left,tip,right),twins in pool.items():
            for a,b in combinations(twins,2):
                if a['block']==b['block']: continue
                witnesses.append(dict(mode=a['mode'],triangle=tri,echo=a['echo'],left=left,right=right,
                    recorded_tip=tip,first=a['start'],first_cups=a['cups'],second=b['start'],second_cups=b['cups']))
c.save(out/'witnesses.tsv',witnesses)
# Check only the photographs linked in the account. The test uses existing book data.
for t in c.rows(out/'sources.tsv'):
    assert sha256((c.ROOT/t['file']).read_bytes()).hexdigest()==t['sha256']


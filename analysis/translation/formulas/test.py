"""Section 9. Run from repository root with Python 3.11+."""
from pathlib import Path
from collections import defaultdict, Counter
import csv, sys, random, re, statistics
D=Path(__file__).resolve().parent
A=D.parents[1]
sys.path.insert(0,str(A/'shelf-study'))
from corpus import read, table, load, ok, slug, sha
assert sha(D/'predictions.md')==(D/'predictions.sha256').read_text().split()[0]
scans={int(x['order']):x for x in read(A.parent/'index.csv',',')}
rr=load(True)
herbs={int(x['scan']) for x in read(A/'herbal-index/voynich.tsv') if x['id'].startswith('H')}
def g(x):return tuple('G'+t for t in x.split())
S=dict(A=g('87 54'), B=g('5 296 64 75'), C=g('1 87 3a 296 64 75'), D=g('1 87 3a 296 296 64 75'), X=g('2 296 87 63'), Y=g('2 87 54'))
def query(key): return sum((S[c] for c in key),())
def pool(t):return tuple('G3' if x in ('G3a','G3b','G3u') else x for x in t)
def pieces(r,rule):
    if rule=='group':return list(r.groups)
    if rule=='trial':return sorted(r.trial)
def loc(r,a,b):
    v=r.at(a,b)
    idx=scans[r.s]
    return dict(scan=r.s,folio=idx['yale_label'],row=r.n,kind=r.k,domain=r.d,first=v['first'],last=v['last'],box=v['box'],marks=v['actual'],local='../../../'+idx['file'],yale=idx['yale_original_url'],book='../../reading-book/index.html#%d/%d/%d'%(r.s,v['first'],v['part']))
def fmt(r,a,b):return str(r.m[a][0])+'-'+str(r.m[b-1][0])+'@'+r.at(a,b)['box']
def probes():
    keys='A B C D X Y XY YX AB CD DC DD CC BC BD BCD BDC BCC BDD ABCD ABDC'.split()
    patterns=defaultdict(list)
    for k in keys:
        q=query(k)
        patterns[q[0]].append((k,q,pool(q)))
    for r in rr:
        for i,u in enumerate(r.strict):
            for key,query1,query2 in patterns[u]:
                j=i+len(query1)
                if r.base[i:j]!=query2 or not ok(r,i,j): continue
                yield r,i,j,key,r.strict[i:j]==query1
# Exact hits, retaining interior cuts and the actual variant at every site.
events=[]
def cuts(r,a,b,rule):
    slices=pieces(r,rule)
    return ' '.join(map(str,sorted({n-a for x,y in slices for n in (x,y) if a<=n<=b})))
def aligned(r,a,b,key,rule):
    t=a
    for ch in key:
        if (t,t+len(S[ch])) not in getattr(r,'groups' if rule=='group' else 'trial'): return False
        t+=len(S[ch])
    return t==b
for r,a,b,key,strict in probes():
    before=next(((j,k) for j,k in r.groups if k==a),None)
    after=next(((j,k) for j,k in r.groups if j==b),None)
    ev=dict(pattern=key,strict=int(strict),group=int(aligned(r,a,b,key,'group')),trial=int(aligned(r,a,b,key,'trial')),group_cuts=cuts(r,a,b,'group'),trial_cuts=cuts(r,a,b,'trial'),before=slug(r.strict[slice(*before)]) if before else '',after=slug(r.strict[slice(*after)]) if after else '',**loc(r,a,b))
    events.append(ev)
table(D/'hits.tsv',events)
def summaries():
    for key in 'A B C D X Y XY YX AB CD DC DD CC BC BD BCD BDC BCC BDD ABCD ABDC'.split():
        for strict in (1,0):
            es=[e for e in events if e['pattern']==key and (e['strict'] or not strict)]
            for rule in ['continuous','group','trial']:
                z=[e for e in es if rule=='continuous' or e[rule]]
                ns=[e for e in z if e['scan'] not in (136,153,85)]
                yield dict(pattern=key,mode='strict' if strict else 'G3 pooled',rule=rule,hits=len(z),scans=len({e['scan'] for e in z}),f3r=sum(e['scan']==7 for e in z),f22r=sum(e['scan']==43 for e in z),other_plant_scans=len({e['scan'] for e in z if e['scan'] in herbs-{7,43}}),other_plant_total=len(herbs-{7,43}),f43r=sum(e['scan']==85 for e in z),except_19_scans=len(ns),other_19_has_different_before=sum(bool(e['before']) and '?' not in e['before'] and e['before']!=slug(S['A']) for e in ns),**{d:sum(e['domain']==d for e in z) for d in ['herbal','water','stars','ingredient','zodiac','wheels','other']})
table(D/'counts.tsv',summaries())
placements=read(A/'shelf-study/results/placements.tsv')
def label_test(rule,exclude):
    labels=defaultdict(list)
    for x in placements:
        t=tuple(x['actual'].split())
        if len(t)<4 or '?' in t or int(x['tentative']) or (exclude and x['assigned'] in ('edge','vessel')):continue
        labels[t].append(x['first'])
    sample=defaultdict(list)
    pairs=[]
    for r in rr:
        if r.k!='line' or r.s in (7,181,182,186):continue
        units=pieces(r,rule)
        for (i,j),(k,l) in zip(units,units[1:]):
            if j!=k or j-i!=3 or not ok(r,i,l): continue
            y=r.strict[i:j]==S['Y']
            nxt=r.strict[k:l]
            hit=nxt in labels
            sample[r.s].append((y,hit))
            if y:
                x=i>=4 and r.strict[i-4:i]==S['X'] and ok(r,i-4,i)
                pairs.append(dict(rule=rule,exclude=int(exclude),has_X=int(x),following=slug(nxt),candidate_labels=' '.join(labels.get(nxt,[])),**loc(r,i,l)))
    rng=random.Random(74123)
    n=sum(sum(y for y,h in vals) for vals in sample.values())
    observed=sum(sum(y and h for y,h in vals) for vals in sample.values())
    # Sample as many positions as the number of Y in each scan.
    base=[([int(h) for y,h in vals],sum(y for y,h in vals)) for vals in sample.values() if any(y for y,h in vals)]
    control=[sum(sum(rng.sample(opts,k)) for opts,k in base) for _ in range(9999)]
    matched=[p for p in pairs if p['candidate_labels'] and p['has_X']]
    summary=dict(rule=rule,exclude=int(exclude),label_types=len(labels),rows=sum(len(v) for v in labels.values()),eligible_three=sum(map(len,sample.values())),Y=n,Y_hit=observed,XY=sum(p['has_X'] for p in pairs),XY_hit=len(matched),predicted=round(statistics.mean(control),3),p=(1+sum(v>=observed for v in control))/10000)
    return summary,pairs
sums,pairs=[],[]
for rule in ['group','trial']:
    for exclude in [False,True]:
        summary,ps=label_test(rule,exclude)
        sums.append(summary);pairs.extend(ps)
table(D/'labels.tsv',pairs)
table(D/'label-summary.tsv',sums)
print(sums,flush=True)
lines={(r.s,r.n):r for r in rr if r.k=='line'}
intervals=defaultdict(list)
for x in read(A/'sentences/intervals.tsv'):
    if x['rule']!='excess' or int(x['scan'])==186 or int(x['lines'])<2:continue
    s,i,j=[int(x[f]) for f in ('scan','start','end')]
    intervals[s].append((lines[s,i],lines[s,j]))
def profile(r,rule,pooled,first):
    out={}
    for i,j in (pieces(r,rule)[:4] if first else pieces(r,rule)[-4:]):
        if j-i<4 or not ok(r,i,j):continue
        seq=r.strict[i:j]
        if pooled:seq=pool(seq)
        out.setdefault(seq,[]).append(fmt(r,i,j))
    return out
def star_test(rule,pooled):
    rng=random.Random(19190)
    matched=0; adjacent=0; n=0; near=0
    score=[0]*9999
    for s,spans in sorted(intervals.items()):
        spans.sort(key=lambda pair:pair[0].n)
        left=[profile(a,rule,pooled,True) for a,b in spans]
        right=[profile(b,rule,pooled,False) for a,b in spans]
        k=len(left)
        mat=[[int(bool(l.keys() & r.keys())) for r in right] for l in left]
        for i,(a,b) in enumerate(spans):
            n+=1; matched+=mat[i][i]
            previous=next((j for j,(aa,bb) in enumerate(spans) if bb.n+1==a.n),None)
            if previous is not None:near+=1; adjacent+=mat[i][previous]
            common=sorted(left[i].keys() & right[i].keys())
            rows.append(dict(rule=rule,pooled=int(pooled),scan=s,folio=scans[s]['yale_label'],start=a.n,end=b.n,matches=' | '.join(map(slug,common)),initial=' | '.join(', '.join(left[i][t]) for t in common),final=' | '.join(', '.join(right[i][t]) for t in common),previous='' if previous is None else mat[i][previous],local='../../../'+scans[s]['file'],yale=scans[s]['yale_original_url']))
        p=list(range(k))
        for t in range(len(score)):
            rng.shuffle(p)
            score[t]+=sum(row[col] for row,col in zip(mat,p))
    return dict(rule=rule,pooled=int(pooled),scans=len(intervals),entries=n,same=matched,random_mean=round(statistics.mean(score),3),p=(1+sum(v>=matched for v in score))/10000,previous=adjacent,eligible_previous=near)
rows=[]
summary=[star_test(rule,pooled) for rule in ['group','trial'] for pooled in [False,True]]
print(summary)
table(D/'stars.tsv',rows)
table(D/'star-summary.tsv',summary)

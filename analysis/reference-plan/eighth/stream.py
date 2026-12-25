"""Enumerate ordered caption strings and comparable prose in the live inventory."""
from join import *
from itertools import permutations, product
from math import perm
data=list(c.rows(d/'../third/pools/inventory.tsv'))
cp={int(w) for r in data for w in r['words'].split()}
S=range(135,155)
def keyset(seq,strict=False):return tuple(key(g,strict) for g in seq)
def nums(seq):return ' '.join(str(g[0].ink) for g in seq)
def spell(seq):return ' / '.join(fmt(g) for g in seq)
def boxes(seq):return ' / '.join(c.boxes(g) for g in seq)
def describe(seq):
    return dict(other=seq[0][0].scan,row=seq[0][0].line,ink=nums(seq),forms=spell(seq),boxes=boxes(seq),firm=int(f.solid(seq)))
def sets(mode):
    # Ordered by physical row then horizontal position as recorded. Keep the two kinds of inscription separate.
    words={g[0].word:g for s in S for line in f.book[s] for g in c.units([line])}
    good={tuple(g0.ink for g0 in g) for s in S for line in f.book[s] for g in c.units([line],mode)}
    caps=defaultdict(list)
    for r in data:
        if len(r['words'].split())!=1:raise ValueError(r)
        g=words[int(r['words'])]
        caps[g[0].scan,g[0].kind].append(g)
    for k in caps:caps[k].sort(key=lambda g:(g[0].line,g[0].box[0]))
    def ok(g):
        return clean(g) and len(g)>=3 and g[-1].base==y and tuple(m.ink for m in g) in good
    return caps,ok
def poolwindows(mode,n,restrict):
    for s in S if restrict else sorted(p):
        for row,state,groups in rows(s,mode):
            if any(m.word in cp for g in groups for m in g):continue
            for i in range(len(groups)-n+1):
                q=groups[i:i+n]
                if all(clean(g) for g in q) and q[0][0].seg==q[-1][-1].seg:yield q
extra=('G296','G64','G75')
end=('G87','G799')
def target(t,rule):
    return tuple(g if rule=='literal' else g[:-1]+(end if rule=='special' and i==2 else extra) for i,g in enumerate(t))
def matches(pool,forms):
    # Candidate rows keyed by the exact first two positions in each run.
    contenders=pool.get(tuple(g[:2] for g in forms),[])
    for q,r in contenders:
        if r==forms:yield 'literal',q
        if r==target(forms,'insert'):yield 'insert',q
        if len(r)==3 and r==target(forms,'special'):yield 'special',q
        if all(z[:len(g)-1]==g[:-1] for z,g in zip(r,forms)):
            yield 'prefix',q
            if all(len(z)==len(g)+2 and z[-1]==y for z,g in zip(r,forms)):
                yield 'anytwo',q
                if len({z[-3:] for z in r})==1:yield 'sametwo',q
def compare():
    tabs=[];hits=[];checks=[];sh=[];novel=[]
    for mode,strict in [('index',False),('trial',False),('index',True)]:
        cap,ok=sets(mode)
        poolrows={n:defaultdict(list) for n in (2,3)}
        for n in (2,3):
            pool=poolrows[n]
            for w in poolwindows(mode,n,True):
                r=keyset(w,strict)
                pool[tuple(g[:2] for g in r)].append((w,r))
            for (s,k),gs in cap.items():
                for j in range(len(gs)-n+1):
                    t=gs[j:j+n]
                    if not all(ok(g) for g in t):continue
                    a=keyset(t,strict)
                    meta=dict(mode=mode,strict=int(strict),n=n,scan=s,kind=k,source=nums(t),read=spell(t))
                    hh=list(matches(pool,a))
                    for rule,z in hh:hits.append(dict(**meta,rule=rule,**describe(z)))
                    tabs.append(dict(**meta,**{r:sum(b==r for b,z in hh) for r in ('literal','insert','special','prefix','anytwo','sametwo')}))
        for n in (2,3):
            gs=cap[136,'label']
            avail=[g for g in gs if ok(g)]
            for rule in (['literal','insert','prefix','sametwo']+(['special'] if n==3 else [])):
                count=home=src=loc=allord=0;seqs=[];actual=[]
                for t in permutations(avail,n):
                    hh=[z for h,z in matches(poolrows[n],keyset(t,strict)) if h==rule]
                    local=[z for z in hh if z[0][0].scan==136]
                    count+=len(hh);home+=len(local);src+=bool(hh);loc+=bool(local)
                    if local:seqs.append(nums(t))
                    if hh:actual.append(nums(t))
                sh.append(dict(mode=mode,strict=int(strict),n=n,rule=rule,labels=len(gs),eligible=len(avail),tested=perm(len(avail),n),of_all=perm(len(gs),n),pool_hits=count,pool_orders=src,home_hits=home,home_orders=loc,matched=' / '.join(seqs),pool_matched=' / '.join(actual)))
    # independent of scope of comparable captions. Every line in the manuscript.
    cap,ok=sets('index')
    trio=[next(g for g in cap[136,'label'] if g[0].ink==i) for i in (136033001,136034001,136035001)]
    for n in (2,3):
        q=trio[:n];text=keyset(q);pool=defaultdict(list);nrows=0
        for w in poolwindows('index',n,False):
            r=keyset(w);nrows+=1
            if tuple(g[:2] for g in r)==tuple(g[:2] for g in text):pool[tuple(g[:2] for g in r)].append((w,r))
        for rule,z in matches(pool,text):checks.append(dict(n=n,windows=nrows,rule=rule,**describe(z)))
    for fn,t in [('tests',tabs),('successes',hits),('orders',sh),('allbook',checks)]:c.save(d/(fn+'.tsv'),t or [dict(hits=0)])
    for n in (2,3):
        a=[r for r in tabs if r['n']==n and r['mode']=='index' and not r['strict']]
        print(n,len(a),Counter(r['kind'] for r in a))
        for rule in ['literal','insert','special','prefix','anytwo','sametwo']:
            b=[r for r in hits if r['n']==n and r['mode']=='index' and not r['strict'] and r['rule']==rule]
            print(rule,len(b),len(set(r['source'] for r in b)),[r['source'] for r in b if r['scan']==r['other']][:8])
if __name__=='__main__':compare()

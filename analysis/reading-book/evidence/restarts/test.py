"""From analysis/reading-book run python3 -m evidence.restarts.test [--reserve]."""
from collections import defaultdict, Counter
from math import exp, log2
from statistics import mean
from types import SimpleNamespace
import sys
from ..model import HERE, PARTS, RESERVE, rows, book, table, write

OUT=HERE/'restarts'
BLOCKED=PARTS|{129,130}
METHODS=['baseline','closing','opening','both','shorter','longer','positions']
def codes(group):
    return tuple(a.codes for a in group)
def extent(g):
    return [op(a.box[i] for a in g) for i,op in enumerate((min,min,max,max))]
def info(g):
    return str(g[0].ink)+'-'+str(g[-1].ink)+' @ '+','.join(map(str,extent(g)))
def groups(r,p):
    return [j+1 for j,a in enumerate(r.sites[:-1]) if p['evidence'][a.idx][0]=='space']
def extract():
    raw=[t for t in table(HERE.parents[1]/'sentences/endings.tsv') if t['sample']!='pilot' and t['clear_match']=='1']
    scans={int(t['scan']) for t in raw}-BLOCKED
    ps={p['scan']:p for p in book() if p['scan'] in scans}
    rr=rows(ps.values())
    data=[];inside=[]
    for t in raw:
        s,i=int(t['scan']),int(t['row'])
        if s not in scans:continue
        l,r=rr[s][i-1:i+1]
        assert l.next is r and r.n==int(t['next_row']) and r.sites[0].ink==int(t['next_ink'])
        assert l.sites[-1].ink==int(t['ink'].split()[-1])
        a,b=groups(l,ps[s]),groups(r,ps[s])
        if not a or not b:continue
        left,right=l.sites[a[-1]-1:],r.sites[:b[0]+1]
        if any(len({x.seg for x in g})!=1 or not all(codes(g)) for g in (left,right)):continue
        t=SimpleNamespace(scan=s,row=i,star=int(t['star_next']),unused=float(t['unused']),l=left[1:],r=right[:-1],extended=(codes(left),codes(right)))
        t.key=(codes(t.l),codes(t.r))
        t.features={m:features(t,m) for m in METHODS}
        data.append(t)
    for s,pg in rr.items():
        for r in pg:
            if r.kind!='line':continue
            cuts=groups(r,ps[s])
            for i,j,k in zip(cuts,cuts[1:],cuts[2:]):
                g=r.sites[i-1:k+1]
                if len({a.seg for a in g})>1 or not all(codes(g[1:-1])):continue
                l,u=r.sites[i:j],r.sites[j:k]
                inside.append((s,r.n,l,u,(codes(l),codes(u))))
    return data,inside
def features(t,method):
    v={'intercept':1,'unused':5*t.unused}
    v['band',sum(t.unused>=b for b in (0,.05,.1,.15,.25,.5))]=1
    for side,g,ext in zip(['closing','opening'],[t.l,t.r],t.extended):
        c=codes(g)
        x,y,u,w=extent(g)
        for k,arg in [('first',c[0]),('last',c[-1]),('edges',(c[0],c[-1])),('length',len(c)),('width',(u-x)//40)]:
            v[side,k,arg]=1
        v[side,'pixels']=(u-x-150)/100
        if method in [side,'both']:v[side,'unit',c]=1
        if method=='shorter':v[side,'unit',(c[1:] if side=='closing' else c[:-1]) or c]=1
        if method=='longer':v[side,'unit',ext]=1
        if method=='positions':
            for j,a in enumerate(c[1:-1]):v[side,'inside',j,a]=1
    return v
def fit(train,m):
    # Sparse coordinate Newton steps, ridge penalty 2 * ||w||^2 / 2.
    cols=defaultdict(list)
    for i,t in enumerate(train):
        for k,x in t.features[m].items():cols[k].append((i,x,t.star))
    eta=[0.0]*len(train); w=Counter()
    for _ in range(120):
        delta=0
        for k,items in cols.items():
            reg=0 if k=='intercept' else 2
            g,h=-reg*w[k],reg
            for i,x,y in items:
                p=1/(1+exp(-eta[i]))
                g+=x*(y-p)
                h+=x*x*p*(1-p)
            d=g/h
            w[k]+=d
            delta=max(delta,abs(d))
            for i,x,y in items:eta[i]+=d*x
        if delta<1e-6:break
    return w
def score(train,test):
    assert not {t.scan for t in train}&(BLOCKED|RESERVE|{t.scan for t in test})
    for t in test:
        t.pred={}
        t.seen=[]
        for j,c in enumerate(t.key):
            others={u.key[j] for u in train}
            t.seen.append(int(c in others)*(1+int(any((z[0],z[-1])==(c[0],c[-1]) and z!=c for z in others))))
    for m in METHODS:
        w=fit(train,m)
        for t in test:t.pred[m]=sum(w[k]*x for k,x in t.features[m].items())
def transfer(train,sites):
    stars=defaultdict(list)
    for t in train:
        if t.star:stars[t.scan].append(t)
    keys=defaultdict(list);null=Counter();ordinary=Counter(t.key for t in train if not t.star)
    for group in stars.values():
        if len(group)<2:continue
        for a,b in zip(group,group[1:]+group[:1]):
            keys[a.key].append(str(a.scan)+'/'+str(a.row))
            null[a.key[0],b.key[1]]+=1
    halves=[{k[j] for k in keys} for j in (0,1)]
    for s,n,l,r,k in sites:
        yield dict(scan=s,row=n,closing=info(l),opening=info(r),matched_stars=len(keys[k]),shifted=null[k],ordinary=ordinary[k],left_seen=int(k[0] in halves[0]),right_seen=int(k[1] in halves[1]),star_scan_row=' '.join(keys[k]))
def main():
    data,inside=extract()
    isreserve='--reserve' in sys.argv
    prefix='reserve' if isreserve else 'development'
    dev=[t for t in data if t.scan not in RESERVE]
    test=[t for t in data if (t.scan in RESERVE)==isreserve]
    hits=[]
    for leaf in sorted({None if isreserve else (t.scan-1)//2 for t in test}):
        sample=[t for t in test if isreserve or (t.scan-1)//2==leaf]
        train=[t for t in dev if (t.scan-1)//2!=leaf]
        score(train,sample)
        active={t.scan for t in sample}
        hits.extend(transfer(train,[v for v in inside if v[0] in active]))
    results=[]
    for m in METHODS:
        losses=[log2(1+exp((1-2*t.star)*t.pred[m])) for t in test]
        out=dict(model=m,n=len(test),stars=sum(t.star for t in test),bits=round(mean(losses),6))
        for mode in ('all','controlled'):
            votes=Counter()
            for a in test:
                if not a.star:continue
                for b in test:
                    if b.star or a.scan!=b.scan:continue
                    if mode=='controlled' and (abs(a.unused-b.unused)>.05 or a.r[0].codes!=b.r[0].codes):continue
                    votes[(a.pred[m]>b.pred[m])-(a.pred[m]<b.pred[m])]+=1
            out.update({mode+'_wins':votes[1],mode+'_ties':votes[0],mode+'_pairs':sum(votes.values())})
        results.append(out)
    write(OUT/(prefix+'.tsv'),results)
    write(OUT/(prefix+'-interior.tsv'),hits)
    write(OUT/(prefix+'-cases.tsv'),[dict(scan=t.scan,row=t.row,star=t.star,unused=t.unused,closing=info(t.l),opening=info(t.r),closing_seen=t.seen[0],opening_seen=t.seen[1],**{m+'_logit':round(t.pred[m],6) for m in METHODS}) for t in test])
    print(len({t.scan for t in test}),len(hits),[Counter(t.seen[j] for t in test) for j in (0,1)])
    print([(k,sum(bool(t[k]) for t in hits)) for k in ('matched_stars','shifted','ordinary')],sum(t['left_seen']*t['right_seen'] for t in hits))
if __name__=='__main__':main()

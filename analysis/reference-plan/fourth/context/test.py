"""Cross-leaf completion with donor groups on separate sides. See plan.md."""
from pathlib import Path
import sys
from collections import defaultdict, Counter
d=Path(__file__).resolve().parent
sys.path.insert(0,str(d.parent/'full'))
from find import c, triples, key, block, solid, rep
def best(count):
    two=count.most_common(2)
    if two and (len(two)==1 or two[0][1]>two[1][1]): return two[0][0]
def check(divisions,strict):
    items=[]
    left=defaultdict(list);right=defaultdict(list)
    totals=defaultdict(Counter); held=defaultdict(Counter)
    for t in triples(divisions):
        x,w,y=key(t,strict)
        b=block[t[1][0].scan]
        short=w[-1]=='G75'
        for k in ([len(w)-1] if short else range(2,len(w)-1)):
            a=w[:k]; e=w[k:]; i=t[1][0].ink
            items.append((b,t,x,a,e,y,short))
            if short: continue
            left[a,x].append((b,e,i));right[a,y].append((b,e,i))
            totals[a][e]+=1;held[a,b][e]+=1
    cache={};rows=[];details=[]
    for b,t,x,a,e,y,short in items:
        if (a,b) not in cache:
            count=totals[a]-held[a,b]
            cache[a,b]=best(count),len(count)
        freq,n=cache[a,b]
        v=[[r for r in bank.get((a,f),[]) if r[0]!=b] for bank,f in [(left,x),(right,y)]]
        l,r=[best(Counter(u[1] for u in donors)) for donors in v]
        agree=l is not None and l==r
        donors=[[(j,i) for j,w,i in sites if w==l] for sites in v] if agree else [[],[]]
        split=bool(agree and len(set(j for sites in donors for j,i in sites))>1)
        s=t[1][0].scan
        row=dict(scan=s,ink=t[1][0].ink,firm=int(solid(t)),prefix=rep(a),truth=rep(e),options=n,
             common=rep(freq or ()),left=rep(l or ()),right=rep(r or ()),agree=int(agree),independent=int(split),
             changed=int(bool(split and freq and l!=freq)),recovered=int(not short and split and e==l),baseline=int(e==freq),
             kind='short' if short else ('two' if len(e)==2 else 'more'))
        rows.append(row)
        if agree:
            details.append(dict(**row,all_ink=' | '.join(c.addr(z) for z in t),box=c.boxes(t[1]),left_support=' '.join(str(i) for j,i in donors[0]),right_support=' '.join(str(i) for j,i in donors[1])))
    c.save(d/(divisions+('-strict' if strict else '-pooled')+'.tsv'),details)
    for group in ('two','more','both','short'):
        data=[r for r in rows if r['kind']==group or (group=='both' and r['kind']!='short')]
        for test,criterion in [('agree',lambda r:r['agree']),('separate',lambda r:r['independent']),('firm',lambda r:r['independent'] and r['firm']),('override',lambda r:r['changed'])]:
            ok=[r for r in data if criterion(r)]
            choices=defaultdict(set); solved=defaultdict(set)
            for u in ok:
                choices[u['prefix']].add(u['left'])
                if u['truth']==u['left']:solved[u['prefix']].add(u['left'])
            scores.append(dict(cuts=divisions,strict=int(strict),kind=group,test=test,questions=len(data),answers=len(ok),
                sites=len({u['ink'] for u in ok}),base_count=len(choices),different=sum(len(v)>1 for v in choices.values()),
                different_correct=sum(len(v)>1 for v in solved.values()) if group!='short' else '',
                right=sum(u['truth']==u['left'] for u in ok) if group!='short' else '',
                frequent=sum(u['baseline'] for u in ok) if group!='short' else ''))
scores=[]
for div,strict in [('index',True),('index',False),('trial',True)]:check(div,strict)
c.save(d/'scores.tsv',scores)

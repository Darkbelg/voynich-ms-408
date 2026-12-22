"""Run after the reserve is opened. Recreate results in this directory."""
from search import *
from itertools import groupby
import statistics as stats
import json
def rev(k):return (k[0],k[1],k[3],k[2])
def tag(k):return '-'.join(map(str,k))
def compare(blocks,inv):
    size=[len(inv[i]) for i in range(len(inv))]
    fit={}; test=set(); both=set(); par=set()
    for s,seq,_ in blocks:
        for k,pos,frame,p in matches(seq,size):
            if s in c.HOLD:test.add(k);continue
            if fit.setdefault(k,s)!=s:both.add(k)
            if p:par.add(k)
    pri=both & par
    return dict(train=len(fit),reserve=len(test),recur=len(both),parallel=len(pri),
                primary=len(pri & test),replicate=len(both & test),
                opposite=sum(rev(k) in test for k in both))
def shuffle(blocks,rng):
    for s,seq,loc in blocks:
        z=seq.copy()
        for row,inds in groupby(range(len(loc)),key=lambda i:loc[i][0]):
            indices=[i for i in inds if seq[i]]
            words=[seq[i] for i in indices]
            rng.shuffle(words)
            for i,v in zip(indices,words):z[i]=v
        yield s,z,loc
def vehicle(blocks,rng,inv,key):
    # Shuffle only A and V within the same scan, keeping the others fixed.
    f,n,a,v=key; size=[len(inv[i]) for i in range(len(inv))]
    left=set();right=set()
    for s,parts in groupby(blocks,key=lambda b:b[0]):
        parts=list(parts)
        seqs=[seq.copy() for _,seq,_ in parts]
        slots=[(seq,i) for seq in seqs for i,x in enumerate(seq) if x in (a,v)]
        vals=[seq[i] for seq,i in slots]
        if f==0 or a not in vals or v not in vals: continue
        if rng:rng.shuffle(vals)
        for (seq,i),val in zip(slots,vals):seq[i]=val
        for seq in seqs:
            if seq.count(f)<2 or n not in seq:continue
            for k,_,_,_ in matches(seq,size):
                if k==key:left.add(s)
                if k==rev(key):right.add(s)
    return dict(forward_fit=len(left-c.HOLD),opposite_fit=len(right-c.HOLD),
                forward_reserve=len(left&c.HOLD),opposite_reserve=len(right&c.HOLD))
def signs(blocks,inv,key):
    # Exploratory. Same spans in sign space, include inside words, permit touching.
    # Require non-overlap. Convert each 1-group step to 4 signs for upper limits.
    f,n,a,v=(inv[z] for z in key)
    out=[]
    for b,(s,seq,loc) in enumerate(blocks):
        vals=[];src=[]
        for r,i,j in loc:
            vals.extend([r.base[x] if c.ok(r,x,x+1) else '?' for x in range(i,j)])
            src.extend((r,x) for x in range(i,j))
        def find(tok):
            return [x for x in range(len(vals)) if vals[x]==tok[0] and tuple(vals[x:x+len(tok)])==tok]
        F,N,A,V=map(find,(f,n,a,v))
        if not (len(F)>1 and N and A and V):continue
        for i,j in product(F,F):
            if not len(f)<j-i<=32:continue
            if any(0<=i-x-len(n)<=4 for x in N):continue
            if any(i<x<j for x in F):continue
            for x in N:
                if x<i+len(f) or not 0<=j-x-len(n)<=4:continue
                for y,z in product(A,V):
                    if not -20<=y-i<=12 or not -20<=z-j<=20:continue
                    if y+len(a)>x or z<i+len(f) or y>=z:continue
                    if i<y and z<j:continue
                    starts=sorted(zip([i,j,x,y,z],map(len,(f,f,n,a,v))))
                    if any(u+l>w for (u,l),(w,_) in zip(starts,starts[1:])):continue
                    def address(t): r,o=src[t];return f'{r.m[o][0]}.{r.m[o][3]}'
                    out.append(dict(sample='reserve' if s in c.HOLD else 'fit',scan=s,
                                    **{label:address(t) for label,t in zip(['F1','F2','N','A','V'],[i,j,x,y,z])}))
    return out
def main():
    rows=c.load(True)
    # Keep training IDs stable by concatenation.
    rr=sorted(rows,key=lambda r:r.s in c.HOLD)
    blocks,inv=stream(rr)
    fit=[b for b in blocks if b[0] not in c.HOLD]
    test=[b for b in blocks if b[0] in c.HOLD]
    learn=scan(fit,inv)
    reserve=scan(test,inv)
    possible=[k for k,h in learn.items() if ns(h)>=2]
    assert set(map(tag,possible))=={row['hypothesis'] for row in c.read(D/'training.tsv')}
    key,=[k for k in possible if any(x[-1] for x in learn[k])]
    result=[]
    for k in possible:
        row={'hypothesis':tag(k)}
        f,n,a,v=k
        for label,bb in [('fit',fit),('reserve',test)]:
            row[label+'_any_scan']=len({s for s,w,_ in bb if w.count(f)>=2 and n in w and a in w and v in w})
            row[label+'_partial']=len({s for s,w,_ in bb if any(w[i]==f and w[j]==f and n in w[j-2:j] and n not in w[max(0,i-2):i] for i in range(len(w)) for j in range(i+3,min(len(w),i+9)))})
            row[label+'_reverse_near']=len({s for s,w,_ in bb if all(s!=u[0] for u in learn[k]+reserve.get(k,[])) and any(w[i]==v and a in w[i+1:i+6] for i in range(len(w)))})
            h=learn if label=='fit' else reserve
            row[label+'_forward']=ns(h.get(k,[]))
            row[label+'_opposite']=ns(h.get(rev(k),[]))
        result.append(row)
    c.table(D/'results.tsv',result)
    actual=compare(blocks,inv);actual.update(vehicle(blocks,None,inv,key))
    print(actual,flush=True)
    for mode in ('strict','trial'):
        mb,mi=stream(rr,mode)
        print(mode,compare(mb,mi),flush=True)
        a=scan([b for b in mb if b[0] not in c.HOLD],mi)
        t=scan([b for b in mb if b[0] in c.HOLD],mi)
        for k in possible:
            vk=tuple(inv[id] for id in k)
            def same(q):return tuple(tuple(c.norm(x) for x in mi[m]) for m in q)==vk
            choices=[q for q in a if ns(a[q])>=2 and same(q)]
            res=next(z for z in result if z['hypothesis']==tag(k))
            res[mode+'_passes']=len(choices)
            res[mode+'_repeats']=sum(q in t for q in choices)
            res[mode+'_opposite']=sum(rev(q) in t for q in choices)
    c.table(D/'results.tsv',result)
    for label,q in [('same',key),('reversed',rev(key))]:
        ss=signs(blocks,inv,q)
        print(label,len(ss),Counter(a['sample'] for a in ss),flush=True)
        c.table(D/f'signs_{label}.tsv',ss,['sample','scan','F1','F2','N','A','V'])
    rng=random.Random(236131);vrng=random.Random(131236)
    controls=[dict(draw=0,**actual)]
    for i in range(1,200):
        controls.append(dict(draw=i,**compare(shuffle(blocks,rng),inv),**vehicle(blocks,vrng,inv,key)))
    c.table(D/'controls.tsv',controls)
    for k in actual:
        vals=[x[k] for x in controls[1:]]
        print(k,actual[k],min(vals),stats.mean(vals),max(vals),sum(v>=actual[k] for v in vals),sum(v>0 for v in vals))
if __name__=='__main__':main()

"""Count explicit strokes, then select and transfer a binary predictor. Book G13 whole."""
from pathlib import Path
import math,sys,random,itertools,functools,hashlib
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from corpus import *
D=HERE/'count'
def out(name,table,keys=None):
    save('count/'+name+'.tsv',table,keys)
def segments(pp,scan):
    order={122:[35,36,37,38,*range(22,35)],125:range(5,21)}[scan]
    for j in order:
        z=[m for l in pp[scan] for m in l if m.seg==j]
        assert len({m.line for m in z})==1 and z[0].before and z[-1].after
        assert scan==122 or z[-1].trial!='none'
        yield z
def intervals(z):
    for k in range(1,min(4,len(z))+1):
        yield 'start',z[:k]
        yield 'end',z[-k:]
        if k>=2:
            for i in range(len(z)-k+1): yield 'window',z[i:i+k]
    for kind in ['index','trial']:
        for w in units([z],kind):yield kind,w
def indicators(z):
    yes=set()
    parts=defaultdict(list)
    for k,w in intervals(z):
        parts[k,len(w)].append(w)
        if all(m.certain for m in w):
            for strict in (1,0):yes.add((k,strict,seq(w,strict)))
    return yes,parts
def test(ind,f):
    if f in ind[0]:return '1'
    kind,strict,s=f
    for w in ind[1].get((kind,len(s)),[]):
        if all(not m.certain or a==b for m,a,b in zip(w,seq(w,strict),s)):return '?'
    return '0'
def show(f):
    kind,strict,s=f
    return dict(place=kind,strict=strict,codes=' '.join(s))
def longest(zz,values):
    a=b=0
    for x in zz:
        a=a+values[x] if x in values else 0
        b=max(a,b)
    return b or ''
def literals(z):
    zz=[m.base if m.certain else '?' for m in z]
    compound=[sum(x[0]=='G8' for x in m.components) for m in z if m.certain and m.components]
    unpack=[c for m in z for c in (['?'] if not m.certain else [x[0] for x in m.components] if m.components else [m.base])]
    frame=[];bar=[];pref=[]
    for i,x in enumerate(zz):
        if x!='G3':continue
        j=i+1
        while j<len(z) and zz[j] in ('G296','G2'): j+=1
        if j==i+1 or zz[j:j+2]!=['G64','G75']:continue
        body=zz[i+1:j]
        if 'G2' in body:bar.append(str(len(body)+body.count('G2')))
        else:
            frame.append(str(len(body)))
            if i and zz[i-1]=='G54':pref.append(str(len(body)))
    return dict(frame=' '.join(frame),crossed=' '.join(pref),bar_frame=' '.join(bar),
        cups=longest(zz,{'G296':1}),slants=longest(zz,{'G8':1}),
        compound=max(compound,default=''),either=longest(unpack,{'G8':1}),
        feet=longest(zz,{'G296':1,'G2':2}),marked=longest(zz,{'G296':1,'G2':2,'G5':2}))
def metadata(s,zz):
    if s==122:
        a=list(rows(HERE/'sets-a/rays122.tsv'))
        b=list(rows(HERE/'sets-b/radials122.tsv'))
        n=[int(r['stars_clockwise']) for r in a]
        assert n==[int(r['cw_n']) for r in b] and sum(n)==39
        p=[float(r['bearing_deg']) for r in b]
        width=[(x-y)%360 for x,y in zip(p[1:]+p[:1],p)]
        return {'ccw':n,'cw':n[-1:]+n[:-1]},width
    a=list(rows(HERE/'sets-a/arcs125.tsv'))
    b=list(rows(HERE/'sets-b/arcs125.tsv'))
    n=[int(r['n']) for r in b]
    assert sum(n)==45
    A=[v if r['min_count']==r['max_count']==str(v) else None for v,r in zip(n,a)]
    u=[v if not r['adjacent_doubt'] else None for r,v in zip(b,A)]
    counts={'agreed':u,'clear_A':A}
    for l,r,t in itertools.product((0,1),repeat=3):
        q=n[:]
        if l:q[5:7]=[3,3]
        if r:q[13:15]=[4,3]
        if t:q[-1],q[0]=2,4
        counts[f'B{l}{r}{t}']=q
    return counts,[(float(r['end_deg'])-float(r['start_deg']))%360 for r in b]
def string(z):return ''.join('?' if v is None else str(v) for v in z)
def record(s,zz,sets,width):
    result=[]
    for i,z in enumerate(zz):
        q=dict(scan=s,slot=i+1,seg=z[0].seg,n=len(z),width=round(width[i],2),
            unknown=addr([m for m in z if not m.certain]),ink=addr(z),box=boxes(z),
            strict=' '.join(seq(z)),**{k:v[i] for k,v in sets.items()},**literals(z))
        result.append(q)
    out('read'+str(s),result)
    a=[]
    for side,n in sets.items():
        w=width[-1:]+width[:-1] if side=='cw' else width
        for num in sorted(set(n)-{None}):
            ix=[i for i,v in enumerate(n) if v==num]
            t=dict(scan=s,side=side,number=num,cases=len(ix),width=round(sum(w[i] for i in ix)/len(ix),2),
               length=round(sum(len(zz[i]) for i in ix)/len(ix),2))
            for k in literals(zz[0]):
                v=[str(result[i][k]) for i in ix if result[i][k]!='']
                t[k]=f'{v.count(str(num))}/{len(v)}'
            a.append(t)
    out('literal'+str(s),a)
@functools.lru_cache(None)
def prob(n,b,y,h):
    return sum(math.comb(y,t)*math.comb(n-y,b-t) for t in range(h,min(b,y)+1))/math.comb(n,b)
def mask(it):return sum(1<<i for i,x in enumerate(it) if x)
def patterns(ind):
    groups=defaultdict(list)
    for f in sorted(set.union(*(t[0] for t in ind))):
        code=''.join(test(x,f) for x in ind)
        if code.count('1')>=2 and code.count('0')>=2: groups[code].append(f)
    return groups
def score(code,v,num,contrast,train=False):
    pairs=[(x=='1',y==num) for x,y in zip(code,v) if x!='?' and y and (not contrast or y in (2,3))]
    n=len(pairs)
    b=sum(x for x,y in pairs)
    h=sum(x and y for x,y in pairs)
    y=sum(y for x,y in pairs)
    if train and min(b,n-b)<2:return {}
    return dict(observed=n,positive=b,actual=y,both=h,wrong=b-h,missed=y-h,
        correct=n-y-b+2*h,p=prob(n,b,y,h) if n and 0<y<n else 1.)
def selection(group):
    # Express both placements in the coordinates of the illustrated set.
    return {(code if side=='ccw' else code[1:]+code[:1],side):code for code in group for side in ['ccw','cw']}
def search(sel,v):
    for (code,side),spoke in sel.items():
        for contrast in (0,1):
            for num in ([2,3] if contrast else [1,2,3,4]):
                stats=score(code,v,num,contrast,True)
                if stats:yield dict(contrast=contrast,number=num,side=side,spokes=spoke,sets=code,**stats)
def masked(sel):
    return sorted({(mask(x!='?' for x in code),mask(x=='1' for x in code)) for code,side in sel})
def best(m,v):
    a=mask(x==2 for x in v);b=mask(x==3 for x in v);f=(1<<len(v))-1
    res=[1.,1.]
    for ok,yes in m:
        for i,k in ((0,ok),(1,ok&(a|b))):
            n=k.bit_count()
            t=(yes&k).bit_count()
            if min(t,n-t)<2:continue
            for z in (a,b):
                p=prob(n,t,(z&k).bit_count(),(z&yes).bit_count())
                if p<res[i]:res[i]=p
            # One and four occur once. Their smallest tail has one hit.
            if not i and yes&(f^(a|b)):res[i]=min(res[i],t/n)
    return res
def train(pp):
    zz=list(segments(pp,122))
    sets,w=metadata(122,zz)
    record(122,zz,sets,w)
    group=patterns([indicators(z) for z in zz])
    sel=selection(group)
    v=sets['ccw']
    pool=sorted(search(sel,v),key=lambda q:q['p'])
    masks=masked(sel)
    baseline=best(masks,v)
    rng=random.Random(408122)
    null=[]
    for i in range(10000):
        x=v.copy()
        if i:rng.shuffle(x)
        null.append(best(masks,x))
        if i<25:assert null[-1]==[min(r['p'] for r in search(sel,x) if r['contrast']==k) for k in (0,1)]
    rotations=[best(masks,v[i:]+v[:i]) for i in range(len(v))]
    out('all-stars',[dict(**r,**show(f)) for r in pool for f in group[r['spokes']]])
    winners=[]
    for r in pool:
        k=r['contrast']
        if r['p']!=baseline[k]:continue
        for f in group[r['spokes']]:
            winners.append(dict(**r,**show(f),permutation=sum(x[k]<=r['p'] for x in null),
                family=sum(min(x)<=r['p'] for x in null),draws=len(null),
                rotations=sum(x[k]<=r['p'] for x in rotations),denom=len(v)))
    out('predictions',winners)
    print(len(sel),len(pool),len(winners))
    for f in winners[:4]:print(f)
def forecasts():
    for r in rows(D/'predictions.tsv'):
        yield (r['place'],int(r['strict']),tuple(r['codes'].split())),int(r['contrast']),int(r['number'])
def checkfreeze():
    for l in (D/'freeze.sha256').read_text().splitlines():
        h,f=l.split()
        assert hashlib.sha256((D/f).read_bytes()).hexdigest()==h,f
def transfer(pp):
    checkfreeze()
    zz=list(segments(pp,125))
    sets,w=metadata(125,zz)
    record(125,zz,sets,w)
    data=[]
    for f,k,target in forecasts():
        pred=''.join(test(indicators(z),f) for z in zz)
        for side,v in sets.items():
            results=[score(pred,v[i:]+v[:i],target,k) for i in range(len(v))]
            data.append(dict(**show(f),number=target,contrast=k,side=side,pattern=pred,n=string(v),
                     **results[0],rotations=sum(q['p']<=results[0]['p'] for q in results)))
    out('transfer',data)
    print(data[0])
if __name__=='__main__':
    pp=pages()
    train(pp)
    transfer(pp)

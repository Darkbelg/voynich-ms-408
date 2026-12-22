"""Run python3 -B analysis/reading-book/evidence/spaces21/stats.py."""
from probe import OUT, SOURCES, gap, labels, leaf, pairwise, parts, segments, sig, six, sixturn, turns, write
from collections import defaultdict, Counter
from functools import lru_cache
from itertools import takewhile
from math import sqrt
from statistics import median

def matrix(rows):
    """Mean and variance of the score sum over a uniform random column permutation."""
    n=len(rows)
    obs=sum(row[i] for i,row in enumerate(rows))
    sums=[sum(row) for row in rows]
    total=sum(sums)
    if n==1:
        return obs,total,0
    cols=list(map(sum,zip(*rows)))
    var=(sum(x*x for row in rows for x in row)-sum(x*x for x in sums+cols)/n+(total/n)**2)/(n-1)
    return obs,total/n,max(0,var)

def test(t,name,pairs,score):
    for k in ('scan','start','end','pair'):
        d=defaultdict(list)
        for a,b in pairs:
            d[a[0].s,a[-1].val if k in ('end','pair') else '',b[0].val if k in ('start','pair') else ''].append((a,b))
        out=[]
        for v in d.values():
            M=[[score(a,b) for _,b in v] for a,_ in v]
            out.append(matrix(M))
        x,y,z=map(sum,zip(*out))
        summary.append(dict(px=t,score=name,control=k,turns=len(pairs),observed=x,expected=round(y,5),
                            sd=round(sqrt(z),5),variable=sum(c>1e-10 for a,b,c in out)))

@lru_cache(None)
def votes(z,key):
    return [gap(w[2],w[3]) for w in six.get(key,[]) if leaf(w[0].s)!=z]

def ids(vals):
    return ' '.join(map(str,vals))

def location(w):
    a=w[0]
    return dict(scan=a.s,folio=SOURCES[a.s]['folio'],row=a.n,ink=ids(x.ink for x in w),
                boxes=' | '.join(ids(x.box) for x in w),forms=ids(sig(w)),
                gaps=ids(gap(x,y) for x,y in pairwise(w)),local=SOURCES[a.s]['local'],yale=SOURCES[a.s]['yale'])

def turn(a,b):
    return dict(left=a[-1].ink,right=b[0].ink,decision=a[-1].cut,grade=a[-1].grade,
                **location(a),next_row=b[0].n,next_ink=ids(x.ink for x in b),
                next_boxes=' | '.join(ids(x.box) for x in b),next_forms=ids(sig(b)),next_gaps=ids(gap(x,y) for x,y in pairwise(b)))

def status(v,t):
    if len(v)<3:
        return 'few'
    n=sum(x<t for x in v)
    return 'tight' if 5*n>=4*len(v) else 'wide' if 5*n<=len(v) else 'mixed'

def evaluate(t):
    gs,ts=parts(t)
    @lru_cache(None)
    def count(z,key):
        return sum(leaf(w[0].s)!=z for w in gs.get(key,[]))
    for n in (1,3):
        test(t,'bounded'+str(n),ts,lambda a,b:int(count(leaf(a[0].s),sig(a+b))>=n))
    for a,b in ts:
        z=leaf(a[0].s)
        hits=count(z,sig(a+b))
        if hits:
            bounded.append(dict(px=t,whole=hits,first=count(z,sig(a)),second=count(z,sig(b)),**turn(a,b)))
    for kind in ('tight','wide'):
        test(t,kind,sixturn,lambda a,b:int(status(votes(leaf(a[0].s),sig(a+b)),t)==kind))

# Leave out the test leaf when checking whether the sixth place helps at all.
def calibrate(t):
    pools=defaultdict(Counter)
    for key,windows in six.items():
        for w in windows:
            z=leaf(w[0].s)
            g=gap(w[2],w[3])<t
            for k in (key[2:4],key[:4],("right",)+key[-4:],key[:5],key):
                pools[k][g]+=1
                pools[k][z,g]+=1
    checks=defaultdict(Counter)
    for key,windows in six.items():
        for w in windows:
            z=leaf(w[0].s)
            g=gap(w[2],w[3])<t
            def guess(k):
                q=pools[k]
                return tuple(q[c]-q[z,c] for c in (False,True))
            wide,tight=guess(key)
            if wide+tight<3 or wide==tight:
                continue
            for model,k in [('pair',key[2:4]),('first4',key[:4]),('last4',('right',)+key[-4:]),('first5',key[:5])]:
                u,v=guess(k)
                if u==v:
                    continue
                for group in ['all']+(['selected'] if key[:4]==target[:4] else []):
                    hit=(tight>wide)==g
                    old=(v>u)==g
                    checks[group,model].update(dict(n=1,six=hit,short=old,gain=hit and not old,loss=old and not hit))
    return [dict(px=t,group=g,model=m,**c) for (g,m),c in checks.items()]

def common(l,r):
    return sum(1 for _ in takewhile(lambda ab:ab[0].val and ab[0].val==ab[1].val, zip(l[::-1],r[::-1])))

def endings():
    final={(u[0].s,u[0].n):u for u in segments}
    ends=defaultdict(list)
    for l,r in turns:
        ends[l[0].s].append((l,final[r[0].s,r[0].n]))
    totals=[]
    details=[]
    for n in (3,4,5,6,7,8,9):
        ntest=obs=0
        exp=0
        for s,choices in ends.items():
            for a,b in choices:
                if n>len(a) or not all(sig(a[-n:])):
                    continue
                ok=[u for _,u in choices if u[0].n!=a[0].n and len(u)>=n and all(sig(u[-n:]))]
                if b not in ok or len(ok)<2:
                    continue
                ntest+=1
                exp+=sum(common(a,u)>=n for u in ok)/len(ok)
                obs+=common(a,b)>=n
                if n==6 and common(a,b)>=6:
                    details.append(dict(equal=common(a,b),alternatives=len(ok)-1,others_equal=sum(common(a,u)>=6 for u in ok if u!=b),
                                        following_end=b[-1].cut,**turn(a[-6:],b[-6:])))
        totals.append(dict(sites=n,eligible=ntest,equal=obs,expected=round(exp,4)))
    write(OUT/'endings.tsv',totals)
    write(OUT/'paired-ends.tsv',details)

summary=[]
bounded=[]
target=next(sig(a+b) for a,b in sixturn if a[-1].ink==120004040)
examples=[]
for a,b in sixturn:
    v=votes(leaf(a[0].s),sig(a+b))
    examples.append(dict(**turn(a,b),matches=len(v),tight15=sum(x<15 for x in v),kind15=status(v,15),median=median(v) if v else ''))
write(OUT/'turns.tsv',examples)
labelrows=[]
for w in labels:
    if sig(w) in (target[:3],target[3:],target):
        loc=location(w)
        del loc['gaps']  # Some labels are rotated.
        labelrows.append(loc)
write(OUT/'labels.tsv',labelrows)
comp=[]
for key,windows in six.items():
    if key[2:4]!=target[2:4]:
        continue
    for w in windows:
        comp.append(dict(left=int(key[:3]==target[:3]),right=int(key[-3:]==target[-3:]),middle=w[2].ink,
                         center=gap(w[2],w[3]),decision=w[2].cut,grade=w[2].grade,**location(w)))
context=[]
for u in segments:
    if u[0].s==120 and u[0].n in (4,5):
        context.append(location(u))
write(OUT/'context.tsv',context)
write(OUT/'same-pair.tsv',sorted(comp,key=lambda x:(-x['left'],-x['right'],x['scan'],x['middle'])))
check=[]
for t in (15,10,20):
    evaluate(t)
    check.extend(calibrate(t))
write(OUT/'calibrate.tsv',check)
write(OUT/'bounded.tsv',bounded)
write(OUT/'results.tsv',summary)
endings()
print(len(turns),'ordinary turns,',len(sixturn),'usable triples,',sum(map(len,six.values())),'straight sixes.')
print(Counter((a['kind15'],a['decision'],a['grade']) for a in examples))

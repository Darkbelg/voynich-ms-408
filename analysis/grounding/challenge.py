from evaluate import *
from packet import packet, page_rows

def book_all():
    ns=sorted({int(r['scan']) for r in read(WORDS) if int(r['segment'])<900})
    return corpus(ns)

def inventory(book):
    leads={'root':DRUG['taper'][1:], 'flow':'G64 G57', 'flow3':'G64 G57 G63',
           'flow6':'G64 G57 G8 G63 G87 G54', 'red':'G5 G296 G87 G63'}
    rows=[]
    for n,runs in book.items():
        byseg=Counter(w.segment for w in runs.values())
        for w in runs.values():
            for k,raw in leads.items():
                target=tuple(raw.split())
                if len(target)>len(w.seq):continue
                try:i=next(i for i in range(len(w.seq)-len(target)+1) if w.seq[i:i+len(target)]==target)
                except StopIteration:continue
                role='whole' if len(w.seq)==len(target) else 'initial' if i==0 else 'end' if i+len(target)==len(w.seq) else 'internal'
                if k in ('root','red') and role!='whole':continue
                rows.append(dict(lead=k,role=role,scan_label=INDEX[n]['yale_label'],segment_runs=byseg[w.segment],
                            focus=w.items[i][2],**w.details()))
    save(RES/'concordance.tsv',rows)
    return rows

def compare_heads(book,rows):
    hits=defaultdict(list)
    for r in rows:
        if r['lead']=='root':
            w=book[r['scan']][r['run']]
            hits[w.n].append(int(w.items[1][2]))
    items=[]
    for n in sorted(hits):
        raw=page_rows(n)
        other=next(r[0] for r in raw if r[2]=='Group 3' and r[0] not in hits[n])
        for ink in hits[n]+[other]:
            items.append((n,next(r for r in raw if r[0]==ink)))
    packet(items,'checktops')

def pairs(test,book):
    s=split(test)
    group=observations(s,book,'both',test)
    stage='test' if test else 'develop'
    pick={r['target']:r['key'] for r in read(DES/'predictions.tsv')}
    for k in BOT:
        def length(obs):return sum(len(w.seq) for w in obs[3])
        def flag(obs):return int(any(pick[k] in w.keys for w in obs[3]))
        positive=[z for z in group[k] if z[2]]
        negative=[z for z in group[k] if not z[2]]
        edges=sorted((abs(length(a)-length(b)),a,b) for a in positive for b in negative
                     if not (leaves(a[0])&leaves(b[0])))
        used=set()
        for d,a,b in edges:
            if a[0] in used or b[0] in used:continue
            used.update([a[0],b[0]])
            yield dict(stage=stage,target=k,mode='length',yes=a[0],no=b[0],length1=length(a),
                       length2=length(b),hit=flag(a),contrast=flag(b))

    a,b=captions('sky',s['sky'],book)
    for n in s['sky']:
        lengths=Counter(w.segment for w in book[n].values())
        starts=[w for w in book[n].values() if a.get((n,w.r))==b.get((n,w.r))==('pair' if test else 'star')]
        controls=[w for w in book[n].values() if (n,w.r) not in a and (n,w.r) not in b and lengths[w.segment]>=4]
        for strict in (False,True):
            edges=sorted((abs(len(w.seq)-len(v.seq)),w.distance(v.x,v.y),w.r,v.r)
                         for w in starts for v in controls if not strict or (w.strict and v.strict))
            used=set()
            for d,_,r,u in edges:
                if d>1 or r in used or u in used: continue
                used.update([r,u])
                w,v=book[n][r],book[n][u]
                for loc in ('initial','any'):
                    for k in (2,3):
                        token=tuple(['G87','G3','G87'][:k])
                        def match(z):
                            return int(z.seq[:k]==token if loc=='initial' else '+'+' '.join(token) in z.keys)
                        yield dict(stage=stage,target='star'+str(k),mode=loc+('_strict' if strict else ''),
                                   yes=r,no=u,length1=len(w.seq),length2=len(v.seq),hit=match(w),contrast=match(v))

def pair_stats(rows):
    for k in sorted({(x['target'],x['stage'],x['mode']) for x in rows}):
        rr=[r for r in rows if (r['target'],r['stage'],r['mode'])==k]
        plus=sum(r['hit']>r['contrast'] for r in rr)
        minus=sum(r['hit']<r['contrast'] for r in rr)
        p=sum(math.comb(plus+minus,j) for j in range(plus,plus+minus+1))/2**(plus+minus)
        yield dict(target=k[0],stage=k[1],mode=k[2],pairs=len(rr),hits=sum(r['hit'] for r in rr),
                   controls=sum(r['contrast'] for r in rr),only_positive=plus,only_control=minus,nominal=round(p,6))

def conditional(obs,key):
    """One-sided exact tail, fixing number of target tags and number of hits in each scan."""
    from fractions import Fraction
    d={0:Fraction(1)}
    observed=0
    informative=[]
    for scan in sorted(set(r[0] for r in obs)):
        rows=[(v,key in ws[0].keys) for n,label,v,ws in obs if n==scan]
        N=len(rows)
        P=sum(z[0] for z in rows)
        K=sum(z[1] for z in rows)
        observed+=sum(v and hit for v,hit in rows)
        out=defaultdict(Fraction)
        if 0<P<N and 0<K<N:informative.append(scan)
        for i in range(max(0,K-N+P),min(K,P)+1):
            prob=Fraction(math.comb(P,i)*math.comb(N-P,K-i),math.comb(N,K))
            for j,p in d.items():out[i+j]+=p*prob
        d=out
    assert sum(d.values())==1
    return dict(observed=observed,informative=' '.join(map(str,informative)),
                exact=str(sum(p for j,p in d.items() if j>=observed)))

def describe_heads(which,targets):
    ratings=[{int(r['sample']):r for r in read(READ/(which+'-'+who+'.tsv'))} for who in 'ab']
    for row in read(DES/(which+'.tsv')):
        i=int(row['sample'])
        a,b=[d[i] for d in ratings]
        yield dict(series=which,run=row['word'],focus=row['ink'],sample=i,
                   role='target' if int(row['word']) in targets else 'control',
                   projection_a=a['projection'],projection_b=b['projection'],
                   closed_a=a['closed'],closed_b=b['closed'])

def arcs(rows):
    for r in rows:
        if r['lead']!='flow': continue
        seq=r['seq'].split()
        stem='G87 G3 G296 G64 G57'.split()
        if not any(seq[i:i+5]==stem for i in range(len(seq)-4)):continue
        code='exact' if seq==stem+['G54'] else 'rival' if seq==stem+['G63'] else 'start' if seq[:5]==stem else 'inside'
        yield dict(match=code,**r)

def followups(book,rows):
    records=[]
    screens=[]
    controls=[]
    for test in (False,True):
        s=split(test)
        stage='test' if test else 'develop'
        for who in ('both','a','b'):
            data=observations(s,book,who,test)
            for k in ANA:
                records.append(dict(target=k,stage=stage,reader=who,**conditional(data[k],pick[k])))
        for kind in ('sky','figures'):
            a,b=captions(kind,s[kind],book)
            for label in sorted(set(a.values())):
                ws=[book[n][r] for (n,r),lab in a.items() if lab==label and b.get((n,r))==label]
                if not ws:continue
                for name,pattern in [('star2','G87 G3'),('star3','G87 G3 G87'),
                                     ('pipe','G64 G57'),('pipe3','G64 G57 G63'),('vessel','G87 G3 G57 G63')]:
                    code=tuple(pattern.split())
                    initial=[w.r for w in ws if w.seq[:len(code)]==code]
                    anypos=[w.r for w in ws if any(w.seq[i:i+len(code)]==code for i in range(len(w.seq)-len(code)+1))]
                    screens.append(dict(stage=stage,kind=kind,label=label,name=name,count=len(ws),
                         initial=len(initial),anywhere=len(anypos),initial_runs=' '.join(map(str,initial)),
                         anywhere_runs=' '.join(map(str,anypos))))
        controls.extend(pairs(test,book))
    save(RES/'pairs.tsv',controls)
    save(RES/'pair-summary.tsv',pair_stats(controls))
    save(RES/'conditional.tsv',records)
    save(RES/'cross-check.tsv',screens)
    rr=list(arcs(rows))
    save(RES/'arches.tsv',rr)
    print('arch comparison',Counter(r['match'] for r in rr))
    if (READ/'archtops-b.tsv').exists() and (READ/'archtops-a.tsv').exists():
        target={r['run'] for r in rows if r['lead']=='root'}
        other={r['run'] for r in rr if r['match']=='exact'}
        save(RES/'heads.tsv',[*describe_heads('checktops',target),*describe_heads('archtops',other)])

if __name__=='__main__':
    pick=check()
    book=book_all()
    rows=inventory(book)
    compare_heads(book,rows)
    followups(book,rows)
    print(sum(map(len,book.values())), 'runs surveyed')

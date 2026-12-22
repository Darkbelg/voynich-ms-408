"""Preserve local dependence and assess the neighbouring counts for other bases."""
from audit import *
from fractions import Fraction
from statistics import mean
def join(a,b):
    out=Counter()
    for x,n in a.items():
        for y,m in b.items():out[x+y]+=n*m
    return out
def graph(v,edges):
    # DP for arbitrary selected pairs. Retain the previous binary states only
    # until the last neighbour of each node has been reached.
    on=sum(r['count']==1 for r in v)
    if on==0 or on==len(v):return Counter({0:1})
    n=len(v);front=[];past=defaultdict(list);last=list(range(n))
    for i,j in edges:
        past[j].append(i);last[i]=max(last[i],j)
    pm=Counter({(0,0,()):1})
    for j in range(n):
        merge=[front.index(i) for i in past[j]]
        carry=[i for i,k in enumerate(front+[j]) if last[k]>j]
        tmp=Counter()
        for (used,x,bits),m in pm.items():
            for value in (0,1):
                if used+value>on or used+value+n-j-1<on:continue
                ns=bits+(value,)
                tmp[used+value,x+sum(bits[i]!=value for i in merge),tuple(ns[i] for i in carry)]+=m
        pm=tmp
        front=[(front+[j])[i] for i in carry]
    a=Counter({x:m for (used,x,bits),m in pm.items()})
    assert a.total()==comb(n,on)
    return a
def others(mode):
    rows=data(mode);out=[]
    for base in ('G63','G64','bare','all other'):
        valid=lambda r: (r['base']!='G63' if base=='all other' else r['base']==('' if base=='bare' else base))
        strata=group([r for r in rows if valid(r)],lambda r:(r['scan'],r['base']))
        for test in ['same entry','same line','at most one line','at most three lines','next']:
            k=obs=0;pm=Counter({0:1})
            for key,v in strata.items():
                if len(v)<2:continue
                if test=='next':pairs=list(zip(range(len(v)-1),range(1,len(v))))
                elif test=='same entry':pairs=phi(v,select)
                else:pairs=phi(v,lambda a,b:b['row']-a['row']<={'same line':0,'at most one line':1,'at most three lines':3}[test])
                if not pairs:continue
                k+=len(pairs)
                obs+=sum(v[i]['count']!=v[j]['count'] for i,j in pairs)
                pm=join(pm,graph(v,pairs))
            out.append(dict(mode=mode,base=base,test=test,pairs=k,changed=obs,expected=round(sum(x*n for x,n in pm.items())/pm.total(),4),
                            p=round(sum(n for x,n in pm.items() if x<=obs)/pm.total(),7)))
    return out
def local(mode):
    target_db=target(mode)
    other=group([r for r in data(mode) if r['base']!='G63'],lambda r:r['scan'])
    means={(s,k):mean(x['count']-1 for x in v) for s,rs in other.items() for k,v in group(rs,lambda r:r['base']).items()}
    report=[];sites=[]
    for distance in [0,1,2,4,8,'entry']:
        for adj in ['page','base']:
            pm=Counter({0:1});n=tot=obs=0;expected=Fraction(0)
            for s,v in target_db.items():
                page_other=other[s]
                b0=mean(x['count']-1 for x in page_other)
                def near(a,b):
                    return select(a,b) if distance=='entry' else abs(a['row']-b['row'])<=distance
                def score(q):
                    return round(100*mean((r['count']-1)-(means[s,r['base']] if adj=='base' else b0) for r in q)) if q else 0
                scores=[]
                for x in v:
                    q=[r for r in page_other if near(x,r)]
                    scores.append(score(q))
                    if distance==1 and adj=='base':
                        sites.append(dict(mode=mode,scan=s,row=x['row'],entry=x['entry'],ink=x['ink'],box=x['box'],count=x['count'],
                                   other=len(q),two=sum(r['count']==2 for r in q),expected=round(sum(means[s,r['base']] for r in q),3),
                                   other_ink=' / '.join(r['ink'] for r in q),other_counts=''.join(str(r['count']) for r in q)))
                    n+=int(bool(q));tot+=1
                def stat(w):return sum(u for u,t in zip(scores,w) if t==2)
                obs+=stat([x['count'] for x in v])
                p=Counter(stat(w) for w in permutations(v,'page'))
                expected+=Fraction(sum(k*m for k,m in p.items()),p.total())
                pm=join(pm,p)
            report.append(dict(mode=mode,window=distance,center=adj,covered=n,sites=tot,observed=obs,expected=round(float(expected),3),
                               excess=round((obs-float(expected))/100,4),p_high=round(sum(m for x,m in pm.items() if x>=obs)/pm.total(),7)))
    return report,sites
def rotate(mode,pp):
    # Independently rotate each scan's partition against its ordered rows.
    # Preserve the slant sequence, gaps in groups and full page composition.
    out=[]
    for cover in (False,True):
        db=target(mode,covered=cover)
        pm=Counter({(0,0):1});K=W=0
        for s,v in db.items():
            if len(v)<2:continue
            rr=[l[0].line for l in pp[s] if l[0].kind=='line']
            assert len(set(rr))==len(rr)
            a=[rr.index(x['row']) for x in v]
            ids=[star.get((s,r),'') for r in rr]
            # In second version only rotate within contiguous coverage mask
            # by applying offsets over the sequence of covered rows.
            if cover:
                a=[sum(bool(t) for t in ids[:i]) for i in a]
                ids=[t for t in ids if t]
            hist=Counter()
            for d in range(len(ids)):
                entry=[ids[(i+d)%len(ids)] for i in a]
                edges=[(i,j) for i,j in combinations(range(len(v)),2) if entry[i] and entry[i]==entry[j]]
                k=len(edges);w=sum(v[i]['count']!=v[j]['count'] for i,j in edges)
                if d==0:K+=k;W+=w
                hist[k,w]+=1
            q=Counter()
            for (i,j),m in pm.items():
                for (u,y),n in hist.items():q[i+u,j+y]+=m*n
            pm=q
        for condition,sel in [('all',lambda k:True),('same',lambda k:k==K),('at least',lambda k:k>=K)]:
            p={(k,w):v for (k,w),v in pm.items() if sel(k)}
            n=sum(p.values())
            out.append(dict(mode=mode,rows='covered' if cover else 'all',condition=condition,pairs=K,changed=W,
                        expected_pairs=round(sum(k*v for (k,w),v in p.items())/n,3),expected_changes=round(sum(w*v for (k,w),v in p.items())/n,3),
                        weight=round(n/pm.total(),7),p_changes=round(sum(v for (k,w),v in p.items() if w<=W)/n,7),
                        p_fraction=round(sum(v for (k,w),v in p.items() if k and w*K<=W*k)/n,7)))
    return out
def verify(pp,mode):
    # Verify the full eligible focal inventory against the reading-book export.
    got=[]
    for s,ll in pp.items():
        if s<183:continue
        ww=[u for l in ll if l[0].kind=='line' for u in c.units([l],mode)]
        for i,u in enumerate(ww):
            if len(u)!=2 or u[0].strict!='G63' or u[1].strict not in ['G13.1','G13.2'] or not all(m.certain for m in u):continue
            got.append((s,u[0].line,c.addr(u),c.boxes(u),u[1].strict[-1],i))
    expect=[(r['scan'],r['row'],r['ink'],r['box'],str(r['count']),r['position']) for r in P if r['mode']==mode and r['base']=='G63']
    assert got==expect
def run():
    pp=c.pages()
    summary=[];sites=[];base=[];shifts=[]
    for mode in ('index','trial'):
        verify(pp,mode)
        result,details=local(mode)
        summary+=result;sites+=details
        base+=others(mode);shifts+=rotate(mode,pp)
    put('other-bases',base);put('local',summary);put('sites',sites);put('boundaries',shifts)
if __name__=='__main__':run()

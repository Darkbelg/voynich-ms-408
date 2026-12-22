from diagram import *
def material(pp,s):
    if s==124:
        seg=range(55,63)
        r=[x for x in rows(HERE/'sets-a/wedges124.tsv') if x['outer']=='writing']
        n=[int(x['small_min']) if x['small_min']==x['small_max'] else None for x in r]
        alt=[x['small_max'] for x in r]
        width=[(float(x['to_deg'])-float(x['from_deg']))%360 for x in r]
    else:
        seg=[126,127,128,129,130,125]
        r=list(rows(HERE/'sets-a/wedges126.tsv'))
        n=[int(x['dotted_between']) for x in r]
        alt=[x['arches_between'] for x in r]
        width=[(float(x['next_deg'])-float(x['tip_deg']))%360 for x in r]
    zz=[[m for l in pp[s] for m in l if m.seg==j] for j in seg]
    assert all(w[0].before and w[-1].after for w in zz)
    data=[]
    for i,w in enumerate(zz):
        data.append(dict(scan=s,slot=i+1,seg=seg[i],n=n[i],alt=alt[i],width=round(width[i],2),length=len(w),
            prediction=test(indicators(w),next(forecasts())[0]),codes=' '.join(seq(w)),ink=addr(w),
            box=boxes(w),first=boxes(w[:1]),last=boxes(w[-1:]),**literals(w)))
    out(f'read{s}',data)
    return n,[indicators(w) for w in zz]
def filt(ind):
    return sorted(f for f in set.union(*(t[0] for t in ind)) if f[0] in ('index','trial') or len(f[-1])>=2)
def nominate(pp):
    v,a=material(pp,124)
    data=[]
    for f in filt(a):
        s=''.join(test(x,f) for x in a)
        for t in (4,5):
            res=score(s,v,t,0)
            if res['both']<2:continue
            data.append(dict(**show(f),number=t,pattern=s,**res))
    out('nominate',data)
    pos=[r for r in data if not r['wrong']]
    print(len(data),len(pos))
    for t in (4,5):
        print(t,[r for r in pos if r['number']==t][:6])
def compare(pp):
    v,a=material(pp,124)
    w,b=material(pp,126)
    cand=[q for q in rows(D/'nominate.tsv') if not int(q['wrong'])]
    assert not any(q['number']=='5' for q in cand)
    plan=[int(r['marked']) for r in rows(HERE/'sets-b/radials/central126.tsv')]
    scores=[]
    def f(r):return r['place'],int(r['strict']),tuple(r['codes'].split())
    for r in cand:
        for alt,vv in enumerate((w,plan)):
            s=''.join(test(x,f(r)) for x in b)
            scores.append(dict(**show(f(r)),counts=string(vv),pattern=s,**score(s,vv,4,0)))
    out('partial',scores)
    pairdata=[];res=[]
    for strict in (1,0):
        for kind,k in [('index',0),('trial',0)]+[(s,t) for s in ('window','start','end') for t in (2,3,4)]:
            if kind in ('index','trial'):
                ks=sorted({len(f[-1]) for g in [*a,*b] for f in g[0] if f[0]==kind})
            else:ks=[k]
            for length in ks:
                hits=set()
                for i,x in enumerate(a):
                    for j,y in enumerate(b):
                        shared=[f for f in sorted(x[0]&y[0]) if f[0]==kind and f[1]==strict and len(f[-1])==length]
                        if not shared:continue
                        hits.add((i,j))
                        pairdata.append(dict(strict=strict,place=kind,length=length,A=i+1,B=j+1,stars=v[i],marked=w[j],
                                     alternative=plan[j],forms=' / '.join(' '.join(t[-1]) for t in shared)))
                for vv in (w,plan):
                    dist=sorted(set(itertools.permutations(vv)))
                    def tally(y):
                        return sum(v[i]==y[j] for i,j in hits)
                    same=sum(x==y for x in v if x for y in vv)
                    tot=(len(v)-1)*len(vv)
                    actual=tally(vv)
                    res.append(dict(strict=strict,place=kind,length=length,rule=string(vv),same=same,same_hit=actual,
                      different=tot-same,different_hit=sum(v[i]!=None for i,j in hits)-actual,
                      ge=sum(tally(y)>=actual for y in dist),permutations=len(dist)))
    out('matches',pairdata)
    out('repeat',res)
if __name__=='__main__':
    pp=pages()
    nominate(pp)
    compare(pp)

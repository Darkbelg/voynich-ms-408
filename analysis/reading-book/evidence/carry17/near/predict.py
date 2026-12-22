"""Rescore carry17 with local recurrence after checking all frozen predictions."""
from pathlib import Path
import inspect,sys,csv,math
from collections import Counter,defaultdict
from functools import lru_cache
from statistics import mean
O=Path(__file__).resolve().parent
sys.path.insert(0,str(O.parents[2]))
from evidence.carry17.predict import read,fit,edition,rows,eligible,table,write
P=O.parent

def prepare(data,hs,f):
    predict=fit(data,hs,f)
    # Reuse the parent model's exact candidates, counts and normalising constants.
    inner=inspect.getclosurevars(predict).nonlocals
    pool=inner['candidates']
    prob=inner['prob']
    def build(t):
        n=t['length']
        candidates=pool(n,t['width'])
        fr,total=prob(n,())
        freq=[fr[v]/(total-20) for v in candidates]
        def cond(k,prior):
            c,b=prob(n,k)
            return [(c.get(v,0)+20*p)/b for v,p in zip(candidates,prior)]
        l,r=t['left'],t['right']
        a=cond((l,None),freq)
        b=cond((None,r),freq)
        base=cond((l,r),[(i+j)/2 for i,j in zip(a,b)])
        return dict(zip(candidates,base))
    return build

def best(b):
    top=max(b.values(),default=0)
    return top,tuple(v for v,p in b.items() if top-p<1e-14)
def credit(w,win):return (w in win)/max(1,len(win))
def baseline():
    ref={(t['mode'],t['first']):t for t in table(P/'predictions.tsv')}
    result=[]
    for mode in ('book','px'):
        hs,data=read(mode)
        for f in range(7):
            build=prepare(data,hs,f)
            z=[t for t in data if t['band']==f and t['head']]
            count=Counter()
            for t in z:
                w=t['word']
                u=ref.pop((mode,t['first']))
                b=build(t)
                _,win=best(b)
                assert len(b)==int(u['pool']) and (w in b)==int(u['available'])
                assert '|'.join(win)==u['flank_guess'] and credit(w,win)==float(u['flank'])
                if w in b:assert round(math.log2(b[w]/sum(b.values())),8)==float(u['flank_log'])
                count['available']+=int(w in b)
                count['hits']+=credit(w,win)
            result.append(dict(mode=mode,band=f,targets=len(z),**count))
    assert not ref
    print('All reference rows verified',sum(t['targets'] for t in result),flush=True)
    write(O/'baseline.tsv',result)
if __name__=='__main__':baseline()

regions={'prev':(-1,), 'next':(1,), 'near':(-3,-2,-1), 'later':(1,2,3),'earlier':(-6,-5,-4)}
rules=['exact','either','triangle','ring','both','swap','drop']
def analyze(mode,valid,stop):
    hs,data=read(mode)
    words=defaultdict(set)
    for t in data:words[t['scan'],t['row']].add(t['word'])
    @lru_cache(None)
    def context(s,r,name):
        sites=[(s,r+i) for i in regions[name]]
        if any(not words[k] for k in sites):return None
        actual=set().union(*(words[k] for k in sites))
        def alternate(p):
            return {v[len(p):] if v.startswith(p) else p+v for v in actual} - actual
        return actual,alternate('G1 '),alternate('G87 '),alternate('G1 G87 '),{v.partition(' ')[2] for v in actual}
    def usable(s,r,name):
        return all((s,r+i) in valid and words[s,r+i] for i in regions[name])
    for f in range(7):
        build=prepare(data,hs,f)
        for t in data:
            if t['band']!=f:continue
            s,r=t['scan'],t['row']
            ext=not t['head']
            if ext and (s,r-1) not in stop:continue
            names=[k for k in regions if (not ext or k=='prev') and usable(s,r,k)]
            if not names:continue
            w=t['word']
            pool=build(t)
            for fix in [0,1] if t['length']>=4 else [0]:
                if fix:b={v:q for v,q in pool.items() if v.partition(' ')[0]==w.partition(' ')[0]}
                else:b=pool
                top,win=best(b)
                # A boosted site must have at least one fifth of the largest score.
                competitive={v:q for v,q in b.items() if top-5*q<1e-14}
                suffix={v:v.partition(' ')[2] for v in competitive}
                both='prev' in names and 'next' in names
                all3=all(k in names for k in ['near','later','earlier'])
                for name in names:
                    act,tri,ring,pair,short=context(s,r,name)
                    swap={v for v,u in suffix.items() if u in short and v not in act}
                    drop={v for v,u in suffix.items() if (u in act or v in short) and v not in act}
                    masks=(act,act|tri,tri,ring,pair,swap,drop)
                    low=min(0,min(regions[name]))
                    high=max(0,max(regions[name]))
                    crosses=any((s,r+i) in stop for i in range(low,high))
                    rec=dict(mode=mode,scan=s,band=f,row=r,first=t['first'],head=t['head'],length=t['length'],
                             fixed=fix,which=name,pool=len(b),available=int(w in b),repeat=int(w in act),
                             has_triangle=int(w in tri),crosses=int(crosses),balanced=int(both if high-low==1 else all3),
                             base=credit(w,win),guess='|'.join(win))
                    for key,M in zip(rules,masks):
                        a={v:q*5 for v,q in competitive.items() if v in M}
                        if not a:winners=win
                        elif max(a.values())-top>=1e-14:winners=best(a)[1]
                        else:winners=tuple(sorted(set(best(a)[1])|set(win)))
                        rec[key]=credit(w,winners)
                        rec[key+'_change']='|'.join(winners) if winners!=win else ''
                    yield rec
    context.cache_clear()

def execute():
    ps=edition()
    valid=set();stop=set()
    for s,rr in rows(ps).items():
        p=ps[s-1]
        for r in rr:
            if eligible(r,p):valid.add((s,r.n))
            if p['evidence'][r.sites[-1].idx][0]=='stop':stop.add((s,r.n))
    with open(O/'trials.tsv','w') as f:
        writer=None
        for mode in ('book','px'):
            for t in analyze(mode,valid,stop):
                if not writer:
                    writer=csv.DictWriter(f,fieldnames=t.keys(),delimiter='\t',lineterminator='\n')
                    writer.writeheader()
                writer.writerow(t)
            print('Scored',mode,flush=True)
if __name__=='__main__':execute()

"""Search the whole corpus for the four combinations, then repeat selection on random sign orders."""
from honor import *
from random import Random
cue=('G296','G75')
def main():
    F={r['folio']:r['sign'] for r in rows(HERE.parent/'grounding/centres/rings.tsv')}
    info={int(r['run']):(r['folio'],r['band']) for r in rows(HERE.parent/'grounding/centres/rings.tsv')}
    r=next(r for r in rows(D/'honor-markers.tsv') if r['mode']=='index' and r['style']=='strict'
       and r['size']=='2' and r['kind']=='any' and r['fall']=='0' and r['role']=='house'
       and r['side']=='before' and r['mark']==string(cue))
    names={tuple(x.split()[1:]):x.split()[0] for x in r['matches'].split(' | ')}
    pp=pages()
    sites=[];counts=[];edges=defaultdict(set);lex=defaultdict(set)
    test=list(product(('house','honor'),[-1,1],[0,1,2]))
    for mode in ('index','trial'):
        for s,ll in pp.items():
            for l in ll:
                circle=l[0].kind=='ring'
                k,b=info.get(l[0].word,('',''))
                us=list(units([l],mode))
                z=[seq(u) if clean(u) else () for u in us]
                for i,w in enumerate(z):
                    if len(w)<3:continue
                    if k and mode=='index':
                        lex[k].add(w)
                        for side in (-1,1):
                            v=z[(i+side)%len(z)]
                            if not v:continue
                            for size in (0,1,2):
                                if size>len(v):continue
                                a=v if not size else v[-size:] if side<0 else v[:size]
                                edges[k,w].add((side,size,a))
                    if w not in names or not (i or circle) or z[i-1][-2:]!=cue:continue
                    p=names[w]
                    sites.append(dict(mode=mode,planet=p,folio=k,band=b,sign=F.get(k,''),kind=l[0].kind,
                      house=int(F.get(k,'') in dom[p]),prior=string(z[i-1]),**location(us[i-1][-2:]+us[i])))
        for p in sorted(names.values()):
            found=[r for r in sites if r['mode']==mode and r['planet']==p]
            counts.append(dict(mode=mode,planet=p,total=len(found),houses=sum(r['house'] for r in found),
               wheels=string(r['folio'] for r in found if r['folio']),outside=sum(not r['folio'] for r in found)))
    savefile('ending-sites',sites);savefile('ending-counts',counts)
    # Both halves of a given sign must contain the same name or marker.
    W={s:{k for k,t in F.items() if s==t} for s in signs}
    roll=[];gen=Random(40872)
    ps=[p for p in P if p!='Saturn']
    def ways(c):
        return max((distinct(v) for v in c.values() if len(v)>1),default=1 if c else 0)
    for rep in range(2001):
        order=gen.sample(signs,len(signs)) if rep else signs
        d=dict(zip(signs,order))
        match=defaultdict(lambda:defaultdict(set))
        for p in ps:
            h=[k for s in dom[p] if s in d for k in W[d[s]]]
            a=sorted(W[d[exalted[p]]]) if exalted[p] in d else []
            pool=set.intersection(*(lex[k] for k in h+a))
            for w in pool:
                for kind,kk in [('house',h),('honor',a)]:
                    if not kk:continue
                    for side,size,q in set.intersection(*(edges[k,w] for k in kk)):
                        match[kind,side,size][q].add((p,w))
        scores={a+('_before' if b<0 else '_after')+str(c):ways(match[a,b,c]) for a,b,c in test}
        roll.append(dict(draw=rep,order=string(order),best=max(scores.values()),**scores))
    savefile('ending-shuffle',roll)
    print(roll[0]);print(counts)
    print(Counter(r['best'] for r in roll[1:]),Counter(r['house_before2'] for r in roll[1:]))
if __name__=='__main__':main()

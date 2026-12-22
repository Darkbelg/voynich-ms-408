"""Book proposals retained, two forms for the hinge in the root label."""
from stock import *
from itertools import product
heads=('G1','G87','G3')
one=heads+('G13.1',)
short=heads+('G296','G64','G75')
long=heads+('G296','G296','G64','G75')
join=heads+('G2','G64','G75')
Q2=dict(bath=('G87','G54','G3','G13.1'),water=('G5','G296','G75'),other=('G2','G87','G54'),
        bowl=one,label=F,bare=bare,short=short,long=long,joined=join)
pairs={'eleven':one+F+heads,'fifteen':one+F+long,'fourteen':one+F+join,'twelve':one+F+one,
       'bare11':one+bare+heads,'bare15':one+bare+long,'bare12':one+bare+one}
recipes={'plantain':['G64 G5 G296 G75','G5 G296 G75'],'house':['G64 G13.1','G2 G87 G3 G87 G54 G799'],
         'henbane':['G64 G57 G63 G2 G87 G63','G64 G87 G63 G2 G87 G63','G2 G87 G63'],
         'poppy':['G2 G87 G3 G75','G1 G87 G3 G75'],'arch':[string(T)],'ring':[string(ring)]}
def examine(pp):
    types={int(r['scan']):r['class'] for r in rows(HERE/'baths/scans.tsv')}
    stats=[];windows=[];sites=[]
    for mode in ('index','trial','line'):
        for s,ll in pp.items():
            n=Counter()
            for l in ll:
                U=list(units([l],mode))
                z=word(l)
                for name,v in (Q2|pairs).items():
                    for i in span(z,v):
                        g=l[i:i+len(v)]
                        if mode!='line':
                            if name in Q2 and g not in U:continue
                            if name in pairs and (l[i:i+4] not in U or l[i+4:i+8] not in U or
                                 (len(v)!=11 and l[i+8:i+len(v)] not in U)):continue
                        if clean(g) and l[0].kind=='line':n[name]+=1
                        if name in pairs or name in ('long','joined'):
                            windows.append(dict(mode=mode,name=name,kind=l[0].kind,after=string(z[i+len(v):i+len(v)+5]),**location(g)))
            stats.append(dict(mode=mode,scan=s,scene=types.get(s,''),**{k:n[k] for k in (Q2|pairs)}))
    put('bath',stats);put('bath-ink',windows)

def test(pp):
    result=[];matches=[]
    for mode in ('index','trial','line'):
        def locate(ll):
            res=defaultdict(list)
            offset=0
            for l in ll:
                U=list(units([l],mode if mode!='line' else 'index'))
                ix={id(m):i+offset for i,u in enumerate(U) for m in u}
                z=word(l)
                for key,options in recipes.items():
                    for q in options:
                        v=tuple(q.split())
                        for i in span(z,v):
                            g=l[i:i+len(v)]
                            if not clean(g):continue
                            if mode!='line' and g not in U and not (key=='henbane' and len(g)==6 and g[:3] in U and g[3:] in U):continue
                            res[key].append((ix[id(g[0])],ix[id(g[-1])],g))
                offset+=len(U)
            return res
        for scope,texts in [('row',{str(l[0].ink):[l] for s,ll in pp.items() for l in ll if l[0].kind=='line'}),('entry',chapters(pp))]:
            for k,ll in texts.items():
                found=locate(ll)
                def fits(a,b,dist=3):
                    return 0<=b[0]-a[1]-1<=dist
                for stock in ('arch','ring'):
                    terms={'drink':['plantain','house','henbane',stock],'short':['plantain','house',stock],
                       'plaster':['plantain','house','house','plantain'],'hen':['henbane',stock],
                       'ointment':['poppy',stock,'henbane'],'poppy_first':['poppy',stock]}
                    for label,keys in terms.items():
                        for direction in ('forward','reverse'):
                            order=keys if direction=='forward' else keys[::-1]
                            hits=near=0
                            for group in product(*(found[t] for t in order)):
                                if any(not fits(a,b,9999) for a,b in zip(group,group[1:])):continue
                                ok=all(fits(a,b) for a,b in zip(group,group[1:]))
                                near+=int(ok);hits+=1
                                matches.append(dict(mode=mode,scope=scope,place=k,stock=stock,test=label,direction=direction,
                                     near=int(ok),gaps=string([str(b[0]-a[1]-1) for a,b in zip(group,group[1:])]),
                                     sites=' / '.join(addr(g) for _,_,g in group),boxes=' / '.join(boxes(g) for _,_,g in group)))
                            if direction=='reverse' and label=='plaster':continue
                            result.append(dict(mode=mode,scope=scope,stock=stock,test=label,direction=direction,
                                mentions=len(found.get(stock,())),present=int(bool(found.get(stock))),tested=1,success=int(bool(hits)),near=int(bool(near))))
    totals=defaultdict(Counter)
    keys=('mode','scope','stock','test','direction')
    for r in result:
        totals[tuple(r[k] for k in keys)].update({k:n for k,n in r.items() if k not in keys})
    put('drink',[dict(**dict(zip(keys,k)),**n) for k,n in totals.items()])
    put('drink-ink',matches)
if __name__=='__main__':
    pp=pages()
    examine(pp);test(pp)

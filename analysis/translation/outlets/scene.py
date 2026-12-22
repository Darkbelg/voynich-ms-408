"""Exact distributions under within-scan rotation of whole ink rows."""
from path import *
from statistics import median
themes=dict(centre=F,bare=G,opening=A,pair=B,bridge=C,cup=E,bath=('G87','G54','G3','G13.1'),water=('G5','G296','G75'))
S=set(range(135,155))
discovery={140,143,146,150}
def choose(s,y,pad=65):
    return {r['action'] for r in bands if int(r['scan'])==s and int(r['head'])-pad<=y<=int(r['end'])+pad}
bands=list(rows(D/'bands.tsv'))
def height(g):
    return median((m.box[1]+m.box[3])/2 for m in g)
def occurrences(l,key,mode):
    if mode=='line':
        for i in range(len(l)-len(key)+1):
            t=l[i:i+len(key)]
            if code(t)==key and ok(t):yield t
    else:
        for u in units([l],mode):
            if code(u)==key and ok(u):yield u
def run(pp,cp):
    ids={m.word for vv in cp.values() for g in vv for m in g}
    sample={s:sorted([l for l in pp[s] if eligible(l,ids)],key=lambda l:(height(l),l[0].box[0])) for s in sorted(S)}
    table=[];dots=[];probes=[]
    for s,ll in sample.items():
        for l in ll:
            dots.append(dict(y=height(l),count=len(list(units([l]))),adjacent=' '.join(sorted(choose(s,height(l)))),**loc(l)))
            for name,key in themes.items():
                for g in occurrences(l,key,'line'):
                    probes.append(dict(term=name,indexed=int(g in list(units([l]))),trial=int(g in list(units([l],'trial'))),
                        row_y=height(l),site_y=height(g),by_row=' '.join(sorted(choose(s,height(l)))),by_site=' '.join(sorted(choose(s,height(g)))),**loc(g)))
    put('rows',dots)
    put('scene-ink',probes)
    levels=[]
    for mode,name in product(['index','trial','line'],themes):
        hits={s:[sum(1 for g in occurrences(l,themes[name],mode)) for l in ll] for s,ll in sample.items()}
        for action,pad in product(['shower','drain'],[65,0]):
            prob=Counter({0:1});n=affected=positive=nr=no=0
            included=[]
            for s,ll in sample.items():
                flag=[action in choose(s,height(l),pad) for l in ll]
                x=hits[s]
                N=len(ll)
                w=[sum(x[(i+j)%N] for i,on in enumerate(flag) if on) for j in range(N)]
                on=sum(flag)
                cname='discovery' if s in discovery else 'varying' if 0<on<N else 'constant'
                levels.append(dict(mode=mode,name=name,action=action,pad=pad,scan=s,status=cname,rows=N,on=on,hits=sum(x),near=w[0],mean=sum(w)/N))
                if cname!='varying':continue
                included.append(str(s));positive+=int(w[0]>0);affected+=w[0];nr+=N;no+=on;n+=sum(x)
                pool=Counter()
                for (a,b),(c,d) in product(prob.items(),Counter(w).items()):pool[a+c]+=b*d
                prob=pool
            total=sum(prob.values())
            tail=sum(b for a,b in prob.items() if a>=affected)
            p=tail/total
            table.append(dict(mode=mode,name=name,action=action,pad=pad,scans=' '.join(included),rows=nr,on=no,other=nr-no,hits=n,near=affected,elsewhere=n-affected,
                pages=positive,expected=round(sum(a*b for a,b in prob.items())/total,4),tail=tail,total=total,p=round(p,6),adjusted=round(min(1,p*2*len(themes)),6),all_modes=round(min(1,p*12*len(themes)),6)))
    put('site-tests',table)
    put('site-pages',levels)
if __name__=='__main__':
    pp=pages()
    run(pp,caption_list(pp))

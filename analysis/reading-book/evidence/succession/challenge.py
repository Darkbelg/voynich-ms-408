"""Sensitivity to disputed signs and to a length-independent definition of a star."""
from .prepare import *
from ..label15.test import collect,evaluate

def enclosure(ps):
    labels,windows=collect(ps)
    target=next(t for t in labels if t[2][0].ink==119045001)
    base=None
    for how in ('book','omit','loop'):
        pool=labels
        if how=='omit':pool=[t for t in labels if t is not target]
        if how=='loop':
            a=target[2][-2]
            assert a.ink==119045005 and a.codes==(296,)
            a.codes=(64,)
            a.ms=[(m[0],'G64',None,*m[3:]) for m in a.ms]
        result=evaluate(pool,windows,True)
        if base is None:base=result['predictions']
        assert result['predictions']==base
        changes=[r['difference'] for r in result['pairs'] if r['family']=='cup']
        yield dict(study='labels',version=how,feature='enclosed',wins=sum(x>0 for x in changes),losses=sum(x<0 for x in changes),ties=changes.count(0))

def nearby():
    pairs=list(table(HERE/'near15/pairs.tsv'))
    exclude={(t['cut'],t['choice']) for t in table(HERE/'near15/spans.tsv')
             if any(int(t['first'])<=loc<=int(t['to']) for loc in (144029029,204003038,195025017))}
    for cut in sorted({p['cut'] for p in pairs}):
        for how in ('book','omit'):
            use=[p for p in pairs if p['cut']==cut and (how=='book' or not any((cut,p[f]) in exclude for f in ('cup','loop')))]
            for f in ('bowl','sites','parts','next_width'):
                c=Counter(int(p[f]) for p in use)
                yield dict(study='following '+cut,version=how,feature=f,wins=c[1],losses=c[-1],ties=c[0])

def turns(ps):
    items={a.ink:ps[s-1]['evidence'][a.idx] for s,rr in rows(ps).items() for r in rr for a in r.sites[-1:]}
    stats=[]
    for t in table(HERE/'direct15/turns.tsv'):
        if t['clear']!=t['star'] or t['star']!='1' or not t['published']:continue
        d,g,why=items[int(t['last'])]
        stats.append(dict(**t,trial=d,grade=g,basis=why))
    write(OUT/'marked.tsv',stats)
    print(Counter((z['short'],z['trial'],z['grade']) for z in stats))

def tips():
    obs={t['ink']:t for t in reversed(list(table(OUT/'observations.tsv')))}
    out=[]
    for t in table(HERE/'hier15/echo.tsv'):
        a,b=[list(map(int,t[key].split('-'))) for key in ('A','B')]
        if t['direction']=='reverse':continue
        for seq,(lo,hi) in zip('AB',(a,b)):
            for ink in range(lo,hi+1):
                u=obs.get(str(ink))
                if u and u['book']=='G3':
                    out.append(dict(star=t['star'],direction=t['direction'],at=t['at'],seq=seq,**u))
    write(OUT/'echo-tips.tsv',out)

if __name__=='__main__':
    ps=edition()
    tips()
    turns(ps)
    write(OUT/'sensitivity.tsv',[*nearby(),*enclosure(ps)])

"""Compare two independent physical readings to unreviewed predictions."""
from .model import *
from .decisions import assign
readers={39:('reed','rose'),119:('pine','poppy'),131:('alder','ash'),146:('clover','cedar'),175:('ivy','iris'),191:('laurel','lime')}

def codes(s):
    return set() if s=='-' else set(map(int,s.split(',')))

def compare(ps):
    rs=assign(ps,review=False,revised=False)
    m=next(fits(rs,[0]))[1]
    obs=[]
    breaks=[]
    for scan,names in readers.items():
        page=ps[scan-1]
        reports=[{int(t['row']):t for t in table(HERE/'ink'/(name+'.tsv'))} for name in names]
        assert reports[0].keys()==reports[1].keys()
        for row in rs[scan]:
            if row.n not in reports[0] or row.kind=='label': continue
            calls=[u[row.n] for u in reports]
            assert all(int(c['scan'])==scan for c in calls)
            gaps=[(codes(t['clear']),codes(t['doubtful'])) for t in calls]
            valid=set()
            for i,(a,b,role,l,r) in enumerate(row.contexts()):
                if role not in ('line','ring') or a.seg!=b.seg or (role=='ring' and i>=59):continue
                valid.add(a.ink)
                ranks=[2 if a.ink in clear else int(a.ink in doubt) for clear,doubt in gaps]
                ratio,pair,outer,label,(wide,n)=m.score(l,r)
                decision,grade,_=page['evidence'][a.idx]
                d=distance(a,b,role)
                obs.append(dict(scan=scan,row=row.n,ink=a.ink,part=a.part,next=b.ink,left=ranks[0],right=ranks[1],
                        old=a.reason or '-',px=d,score=round(ratio,4) if ratio!=None else '',
                        detached=round(label,4),decision=decision,strength=grade))
            for clear,doubt in gaps:
                assert not clear&doubt and clear|doubt<=valid,(scan,row.n,(clear|doubt)-valid)
            if row.kind=='line':
                breaks.append(dict(scan=scan,row=row.n,left=calls[0]['entry'],right=calls[1]['entry'],
                              earlier='yes' if row.end else 'unsure' if row.unsure else 'no',
                              trial=page['evidence'][row.sites[-1].idx][0],strength=page['evidence'][row.sites[-1].idx][1]))
    write(HERE/'ink'/'agreement.tsv',obs)
    write(HERE/'ink'/'restarts.tsv',breaks)
    print(len(obs),Counter((t['left'],t['right']) for t in obs))
    for k in ['old','strength']:
        print(k,Counter((t[k],t['left']) for t in obs if t['left']==t['right']))
    print(Counter((t['left'],t['right'],t['earlier']) for t in breaks))
    print('Strong conflicts', [t for t in obs if t['strength']=='strong' and max(t['left'],t['right'])==0])
    print('Missed', [t for t in obs if t['decision']=='none' and min(t['left'],t['right'])==2])
    print('Changes',Counter((t['old']=='-',t['left'],t['right']) for t in obs if (t['decision']=='space')==(t['old']=='-')))
if __name__=='__main__':compare(book())

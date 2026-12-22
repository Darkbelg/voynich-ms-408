"""Exploratory checks on the direction and size of the difference."""
from statistics import mean
from test import collect, model, HERE, summarize

def checks(data):
    for s,sites in data.items():
        interiors=[v for v in sites if v.role=='line']
        for t in sites:
            if 'ordinary' not in t.targets:continue
            base=[v for v in interiors if v.row!=t.row]
            same=[v for v in base if t.seq[-1]==v.seq[-1] and abs(t.width-v.width)<=5
                  and abs(t.span-v.span)*5<=t.span]
            n=t.wide+t.close
            for kind,vs in [
                ('any',base),
                ('same',same),
                ('wide',[v for v in same if v.y==1]),
                ('close',[v for v in same if v.y==0]),
                ('support',[v for v in same if n>=10 and v.wide+v.close>=10 and
                            n/2<=v.wide+v.close<=2*n]),
                ('rare',[v for v in same if n==0 and v.wide+v.close==0]),
                ('frequency',same)
            ]:
                if not vs:continue
                scores=[v.p for v in vs]
                target=t.p
                if kind=='frequency':
                    scores=[v.wide+v.close for v in vs]
                    target=n
                if kind=='support':
                    scores=[v.wide/(v.wide+v.close) for v in vs]
                    target=t.wide/n
                yield dict(fold=model.fold(s),kind=kind,scan=s,ink=t.ink,score=target,control=mean(scores),
                           controls=len(vs),ties=scores.count(target),
                           rank=mean((target>p)+.5*(target==p) for p in scores))

def main():
    data=collect()
    cc=list(checks(data))
    summary=[]
    for group in ['development','reserve']:
        for kind in sorted(set(t['kind'] for t in cc)):
            tt=[t for t in cc if t['kind']==kind and (t['fold']==0)==(group=='reserve')]
            if not tt:continue
            summary.append(dict(group=group,kind=kind,mean=round(mean(t['score'] for t in tt),4),
                             controls=round(mean(t['control'] for t in tt),4),**summarize(tt,group=='reserve')))
    model.write(HERE/'checks.tsv',summary)

if __name__=='__main__':main()

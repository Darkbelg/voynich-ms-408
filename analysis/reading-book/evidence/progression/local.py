"""Use no entry boundaries to rank lines. Reveal the star labels after scoring."""
from .test import spots
from .prepare import *
from fractions import Fraction as F

def score(rr):
    groups=defaultdict(lambda:defaultdict(list))
    for r in rr:
        for t in spots(r,{},15):
            if t['triple'] and t['stem']:
                groups[t['stem']][r.n].append(F(t['loop']))
    comparisons=defaultdict(list)
    for byrow in groups.values():
        if len(byrow)<2:continue
        means={k:mean(v) for k,v in byrow.items()}
        for k,v in means.items():comparisons[k].append(v-mean(y for x,y in means.items() if x!=k))
    return {k:mean(v) for k,v in comparisons.items()}

def main():
    ps=edition()
    lines=[]
    pairs=[]
    for s,rr in rows(ps).items():
        if s in PARTS|{129,130} or not 3<=s<=206:continue
        p=ps[s-1]
        ok=[r for r in rr if r.kind=='line' and not r.bad and not r.unsure and r.n not in p.get('detachedRows',[])]
        rates=score(ok)
        block=[]
        for a,b in zip(ok,ok[1:]):
            if a.next is not b:continue
            category='star' if a.sites[-1].reason=='star' else 'other' if a.end or p['evidence'][a.sites[-1].idx][0]=='stop' else 'wrap'
            block.append(dict(scan=s,row=b.n,first=b.sites[0].ink,previous=len(a.sites),sites=len(b.sites),
                score=rates.get(b.n),kind=category))
        lines.extend(block)
        for t in block:
            if t['kind']!='star' or t['score']==None:continue
            for u in block:
                if u['kind']!='wrap' or u['score']==None or abs(t['row']-u['row'])<2:continue
                if abs(t['sites']-u['sites'])>5:continue
                def vote(k):return (t[k]>u[k])-(t[k]<u[k])
                pairs.append(dict(scan=s,star=t['row'],wrap=u['row'],both=int(abs(t['previous']-u['previous'])<=5),
                    exact=int(t['sites']==u['sites']),loop=vote('score'),length=vote('sites')))
    write(OUT/'local-lines.tsv',lines)
    write(OUT/'local-pairs.tsv',pairs)
    print(Counter((a['kind'],a['score']!=None) for a in lines))
    summary=[]
    for test in ('both','current','exact'):
        g=[t for t in pairs if test=='current' or t[test]]
        for k in ('loop','length'):
            grouped=defaultdict(list)
            for t in g:grouped[t['scan'],t['star']].append(F(1+t[k],2))
            scans=defaultdict(list)
            for (s,n),v in grouped.items():scans[s].append(mean(v))
            summary.append(dict(test=test,method=k,pairs=len(g),wins=sum(t[k]>0 for t in g),ties=sum(t[k]==0 for t in g),
                losses=sum(t[k]<0 for t in g),stars=len(grouped),scans=len(scans),
                per_star=round(float(mean(map(mean,grouped.values()))),5) if grouped else '',
                per_scan=round(float(mean(map(mean,scans.values()))),5) if scans else ''))
    write(OUT/'local-scores.tsv',summary)

if __name__=='__main__':main()

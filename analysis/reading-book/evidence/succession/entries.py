"""Rescore cross-leaf matches using actual stars and unmarked controls on the same scans."""
from .prepare import *
from ..hier15.search import census,match,paired,describe
def main():
    ps=edition()
    stars={int(t['last']):t for t in table(HERE/'direct15/turns.tsv') if t['clear']=='1'}
    totals,pairs,copies=[],[],[]
    for side in (1,2):
        turns,inside=census(ps,side)
        eligible=[]
        for t in turns:
            if t.ink not in stars:continue
            u=stars[t.ink]
            assert t.r[0].s[0].ink==int(u['first'])
            t.kind='star' if u['star']=='1' else 'wrap'
            eligible.append(t)
        for mode in ('all','closed','distinct'):
            matched=match(eligible,inside,ps,side,mode,totals)
            if side==2:paired(matched,mode,pairs)
            if mode=='all':
                for t in matched:
                    if t.kind=='star' and t.hit['full']:
                        copies.extend(dict(star=t.ink,side=side,**describe(u,ps)) for u in [t,*t.hit['full']])
        del turns,inside,matched,eligible
    write(OUT/'entries.tsv',[t for t in totals if t['kind']!='other'])
    write(OUT/'lengths.tsv',pairs)
    write(OUT/'copies.tsv',copies)
    for mode in ('all','closed','distinct'):
        z=[p for p in pairs if p['mode']==mode]
        for how in ('win','shorter'):
            by=defaultdict(list)
            for p in z:by[p['star']].append((p[how]+1)/2)
            if by:print(mode,how,len(z),len(by),mean(map(mean,by.values())))
if __name__=='__main__':main()

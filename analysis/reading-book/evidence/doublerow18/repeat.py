"""Exploratory search after comparing the readings on f21r and f42v."""
from .select import O,table,write,edition,rows,full,box,leaf,PARTS,gap,HELD
from itertools import groupby,pairwise
from collections import Counter
def run():
    ps=edition()
    out=[]
    for s,rr in rows(ps).items():
        if s in PARTS|{129,130} or not 3<=s<=206:continue
        p=ps[s-1]
        for r in rr:
            if r.bad or r.unsure or r.kind!='line' or r.n in p.get('detachedRows',[]):continue
            for _,g in groupby(r.sites,key=lambda a:a.seg):
                u=list(g)
                w=[full(a) if a.codes else None for a in u]
                for i in range(len(u)-3):
                    a,b,c,d=u[i:i+4]
                    if w[i:i+2]!=['G87','G63'] or w[i+3]!='G296':continue
                    out.append(dict(scan=s,folio=p['label'],row=r.n,panel='excluded' if leaf(s) in HELD|{leaf(41),leaf(84)} else 'comparison',
                        first=a.ink,third=c.ink,form=w[i+2] or '?',last=d.ink,next=w[i+4] if i+4<len(w) else '',box=box([a,b,c,d]),
                        gap1=gap(a,b),gap2=gap(b,c),gap3=gap(c,d),wordgap=p['evidence'][b.idx][0]))
    write(O/'repeat.tsv',out)
    q=[t for t in out if t['panel']=='comparison']
    print(len(q),Counter(t['form'] for t in q),Counter(t['wordgap'] for t in q),sum(t['gap2']>=15>max(t['gap1'],t['gap3']) for t in q))
if __name__=='__main__':run()

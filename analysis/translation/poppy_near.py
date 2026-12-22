"""Two initial nominations near one another. Exploratory after noticing f44v and f111v."""
from corpus import *
from properties import prob
def main():
    pp=pages()
    a=('G2','G87','G3','G75')
    b=('G87','G3a','G13.2')
    counts=[];results=[]
    for mode in ('index','trial'):
        for strict in (True,False):
            for gap in (0,3):
                for group in ('all','other'):
                    params=[];hits=0;total=0;matches=0
                    for s,ll in pp.items():
                        if group=='other' and s in (13,88,164,196):continue
                        n=x=y=xy=0
                        for l in ll:
                            if l[0].kind!='line': continue
                            us=list(units([l],mode))
                            marks=[i for i,u in enumerate(us) if seq(u,False)==a and all(m.certain for m in u)]
                            total+=len(marks)
                            for j,u in enumerate(us):
                                if len(u)!=3 or not all(m.certain for m in u):continue
                                correct=seq(u)==b if strict else seq(u,False)==('G87','G3','G13')
                                near=[i for i in marks if 0<abs(i-j)<=gap+1]
                                n+=1;x+=correct;y+=bool(near);xy+=correct and bool(near)
                                if correct and near:
                                    for i in near:
                                        matches+=1
                                        if group=='all' and gap==3:
                                            results.append(dict(mode=mode,strict=int(strict),scan=s,row=l[0].line,
                                               intervening=abs(i-j)-1,first='cup' if i<j else 'ring',
                                               cup=addr(us[i]),ring=addr(u),cup_reading=' '.join(seq(us[i])),
                                               ring_reading=' '.join(seq(u)),box=boxes(us[i]+u)))
                        if n and x*y:
                            params.append((n,x,y));hits+=xy
                    tail=prob(tuple(params),hits)
                    counts.append(dict(mode=mode,strict=int(strict),max_gap=gap,group=group,full_runs=total,
                        qualifying=hits,pairs=matches,expected=sum(x*y/n for n,x,y in params),p=tail,adjusted=min(1.,16*tail)))
    save('poppy-near.tsv',results)
    save('poppy-near-tests.tsv',counts)
if __name__=='__main__':main()

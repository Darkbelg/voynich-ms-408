"""New tip observations against a physical gap independently visible on the right."""
from .base import *
from re import sub
def main():
    obs=list(table(OUT/'observations.tsv'))
    sites18={a['ink']:a for a in table(HERE/'fresh18/sites.tsv')}
    recent={i for name in ('restart18','doublerow18','link19','link20') for a in table(HERE/name/'areas.tsv') for i in a['inks'].split()}
    exposure=[]
    for a in obs:
        k=a['ink']
        exposure.append(dict(area=a['area'],**sites18.get(k,dict(ink=k)),recent=int(k in recent)))
    write(OUT/'exposure.tsv',exposure)
    earlier={t['ink'] for t in exposure if t.get('recent') or int(t.get('direct',0)) or int(t.get('packet',0)) or int(t.get('review',0))}
    original=set()
    results=[]
    for area,group in groupby(obs,key=lambda a:a['area']):
        u=list(group)
        if sub('[0-9]+','',area) not in ('reed','lime','larch','oak','yew','pear'):
            original.update(t['ink'] for t in u)
            continue
        def read(i,k):
            return u[i]['reading'+k].strip('[]')
        assert [x['book'] for x in u[1:6]]==['G87','G3','G57','G8','G63']
        def agreed(i):
            return read(i,'1') if read(i,'1')==read(i,'2') else ''
        tip=agreed(2)
        def usable(i):
            return all(u[i]['use'+k]=='1' and u[i]['px'+k].isdigit() for k in '12')
        def width(i):
            return median(int(u[i]['px'+k]) for k in '12') if usable(i) else ''
        def clear(i):
            return int(u[i]['gap1']==u[i]['gap2']=='clear')
        def bg(i):
            return int(u[i+1]['box'].split()[0])-int(u[i]['box'].split()[2])
        eligible=tip in ('G3a','G3b') and usable(5)
        confirmed=all(agreed(i)==u[i]['book'] for i in (1,3,4,5,6)) and all(usable(i) for i in range(1,6))
        results.append(dict(area=area,scan=int(u[0]['scan']),row=u[0]['row'],start=u[1]['ink'],tip=u[2]['ink'],after=u[5]['ink'],
          left=u[0]['book'],right=u[6]['book'],a=u[2]['reading1'],b=u[2]['reading2'],which=tip,low=width(5),box=bg(5),clear=clear(5),before=width(0),beforeBox=bg(0),
          qualified=int(eligible),verified=int(confirmed),earlier=int(any(t['ink'] in earlier for t in u[1:7])),repeat=int(any(t['ink'] in original for t in u[1:7])),
          readingsA=' '.join(t['reading1'] or '-' for t in u[1:7]),readingsB=' '.join(t['reading2'] or '-' for t in u[1:7])))
    assert len(results)==51
    write(OUT/'tips.tsv',results)
    report=[]
    for right in ('G87','G2'):
        for method in ('all','verified','first','G1','firm'):
            v=[t for t in results if t['qualified'] and t['right']==right and (method=='all' or method=='verified' and t['verified'] or method=='first' and not (t['earlier'] or t['repeat']) or method=='G1' and t['left']=='G1' or method=='firm' and t['a']==t['b']==t['which'])]
            a,b=[[t for t in v if t['which']==g] for g in ('G3a','G3b')]
            for metric in ('low','box','clear','before','beforeBox'):
                l,h=[[t for t in u if t[metric]!=''] for u in (a,b)]
                def mid(u):
                    return median(t[metric] for t in u) if u else None
                wins=[(p['scan']==q['scan'],(p[metric]<q[metric])+0.5*(p[metric]==q[metric])) for p in l for q in h]
                same=[x for s,x in wins if s]
                report.append(dict(right=right,method=method,metric=metric,free=len(l),loop=len(h),freeMedian=mid(l),loopMedian=mid(h),
                  pairs=len(wins),wider=mean(x for s,x in wins) if wins else None,within=len(same),withinWider=mean(same) if same else None,
                  freeClear=sum(t['clear'] for t in l),loopClear=sum(t['clear'] for t in h)))
    write(OUT/'tip-scores.tsv',report)
if __name__=='__main__':main()

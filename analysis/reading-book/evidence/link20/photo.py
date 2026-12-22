from .base import *
from .select import main as select
def main():
    obs=list(table(OUT/'observations.tsv'))
    sites18={a['ink']:a for a in table(HERE/'fresh18/sites.tsv')}
    recent={i for name in ('restart18','doublerow18','link19') for a in table(HERE/name/'areas.tsv') for i in a['inks'].split()}
    exposure=[]
    for a in obs:
        k=a['ink']
        exposure.append(dict(area=a['area'],**sites18.get(k,dict(ink=k)),recent=int(k in recent)))
    write(OUT/'exposure.tsv',exposure)
    holes=[]
    for tag,group in zip(('port','sea','cliff','shore'),select().values(),strict=True):
        for j,k in enumerate(group,1):
            t,=[r for r in table(OUT/'open.tsv') if r['close']=='0' and r['ink']==str(k) and int(r['rev'])==int(tag in ('cliff','shore'))]
            x,=[r for r in obs if r['area']==tag+str(j) and int(r['ink'])==k]
            a,b=x['reading1'],x['reading2']
            def norm(g):
                g=g.strip('[]')
                return 'G3' if g in ('G3a','G3b','G3u') else g
            g=norm(a) if norm(a)==norm(b) and a and b else '?'
            holes.append(dict(test=tag,area=x['area'],ink=x['ink'],first=a,second=b,agreed=g,firm=int(a==b==g and g!='?'),context=t['context'],**{s:t[s] for s in ('guess1','guess2','guess3','guess4','box')}))
    write(OUT/'answers.tsv',holes)
    for tag in ('port','sea','cliff','shore'):
        v=[z for z in holes if z['test']==tag and z['agreed']!='?']
        print(tag,len(v),sum(z['firm'] for z in v),[sum(z['agreed']==z[f] for z in v) for f in ('guess1','guess2')])
if __name__=='__main__':main()

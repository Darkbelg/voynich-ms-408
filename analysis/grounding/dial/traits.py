"""Within-ring differences in sign frequencies and excess length. Exact cyclic tests."""
from dial import *
from collections import Counter
import bisect
def consensus():
    a,b=[{int(r['id']):r for r in read('one-'+s+'.tsv')} for s in 'ab']
    result={}
    for r in read('key.tsv'):
        i=int(r['id']); u=a[i];v=b[i]
        t=dict(id=i,panel=int(r['panel']),ring=r['band'],head=int(r['head']),x=r['x'],y=r['y'])
        for k in ['dress','base','head','legs']:
            field='hat' if k=='head' else k
            t[field]=u[k] if u[k]==v[k] else '?'
            t[field+'_votes']=u[k]+v[k]
        result[t['panel'],t['ring'],t['head']]=t
    save('consensus.tsv',list(result.values()))
    return result
def exact(values):
    # Enumerate independently rotated rings. Use two sets of partial sums.
    lhs,rhs=[sorted(map(sum,itertools.product(*v))) for v in [values[::2],values[1::2]]]
    n=len(lhs)*len(rhs);s=sum(a[0] for a in values)
    k=sum(len(rhs)-bisect.bisect_left(rhs,s-a-1e-10) for a in lhs)
    return n,k,s,k/n
def features(rings,con,field,offset,slope):
    measures=[];n0=n1=0;info=[];kinds=[]
    for (p,s),g in rings.items():
        labels=[con[p,s,i+1][field] for i in range(len(g))]
        if not {'0','1'}<=set(labels):continue
        real=[r for r in g if r['n']]
        a=st.mean(r['relative'] for r in real)
        m=st.mean(r['n'] for r in real)
        def feats(r):
            if not r['n']:return None
            c=Counter(r['signs'].replace(' ','').replace('?',''))
            return {k:v/max(1,sum(c.values())) for k,v in c.items()},r['n']-m-(r['relative']-a)*slope
        data=[feats(r) for r in g]
        V=[]
        for shift in range(len(g)):
            sample=[(label,data[(i+offset+shift)%len(g)]) for i,label in enumerate(labels)]
            groups=[[v for lab,v in sample if lab==j and v is not None] for j in ('0','1')]
            x,y=map(len,groups)
            if shift==0:
                n0+=x;n1+=y;info.append(str(p)+s+' '+str(x)+'/'+str(y))
            if not x*y:V.append((0,0));continue
            w=x*y/(x+y)
            averages=[]
            for bunch in groups:
                c=Counter()
                for freq,resid in bunch:c.update(freq)
                averages.append(({k:v/len(bunch) for k,v in c.items()},st.mean(resid for freq,resid in bunch)))
            (f,u),(h,v)=averages
            V.append((w*sum((f.get(k,0)-h.get(k,0))**2 for k in sorted(f.keys()|h.keys())),w*(u-v)**2))
        measures.append(V)
    for j,key in enumerate(['signs','length']):
        if not measures:continue
        n,k,s,p=exact([[v[j] for v in group] for group in measures])
        kinds.append(dict(trait=field,side='before' if offset else 'after',outcome=key,rings=len(measures),negative=n0,positive=n1,score=round(s,6),trials=n,as_high=k,p=round(p,6),adjusted=round(min(1,p*16),6),per_ring=' | '.join(info)))
    return kinds
if __name__=='__main__':
    data=measure(rings130());con=consensus();slope=fit(data)['slope'];records=[]
    for field in ('dress','base','hat','legs'):
        print(field,Counter(r[field] for r in con.values()))
        for offset in (0,-1):records+=features(data,con,field,offset,slope)
    save('traits.tsv',records)


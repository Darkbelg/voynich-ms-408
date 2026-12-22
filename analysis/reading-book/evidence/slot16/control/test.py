"""Extra attachment controls for edition 15. Run with python3 -m evidence.slot16.control.test."""
from ..base import table,write,OUT,HERE,dataset,edition,fit,sign,leaf
from ..fork import counts,cases,nearby
from ..score import parts,tidy,pool
from collections import defaultdict, Counter
from statistics import mean

HEREOUT=OUT/'control'
def key(t):
    return tuple(int(t[k]) for k in ('scan','first','x','last'))

def predict(data):
    # Both external panels have identical exclusions.
    z=list(cases(data,15))
    train=[q for q in z if fit(q['scan'],0)]
    held={key(q):q for q in z if q['panel'] in (0,7)}
    assert len(held)==sum(q['panel'] in (0,7) for q in z)
    assert not {leaf(q['scan']) for q in train} & {leaf(q['scan']) for q in held.values()}
    lookup=defaultdict(Counter)
    for q in train:
        v=q['position']
        for k in [(v,), (v,'R',q['L'][-1]), (v,'L',q['R'][0])]:
            lookup[k][q['answer']]+=1
    write(HEREOUT/'train.tsv',[dict(X=k[0],target=k[1] if len(k)>1 else '',adj=k[-1] if len(k)>1 else '',
        before=n[0],after=n[1]) for k,n in sorted(lookup.items())])
    count,_,_,widths=counts(data,15,0)
    old={(r['first'],r['last']) for r in table(HERE/'unused16/masks.tsv')}
    vis={r['ink']:r['consensus'] for r in table(OUT/'visual.tsv')}
    seen=set()
    for t in table(OUT/'answers.tsv'):
        if pool(t)=='development':continue
        side=t['target']
        h=key(t)
        assert (h,side) not in seen
        seen.add((h,side))
        q=held[h]
        right=side=='R'
        first,last=(t['right'],t['last']) if right else (t['first'],t['left'])
        x=q['position']
        adj=q['L'][-1] if right else q['R'][0]
        u=lookup[x,]
        v=lookup[x,side,adj]
        base=sign(u[1]-u[0])
        local=sign(v[1]-v[0]) or base
        answer=q['answer']
        assert answer==int(t['answer']) and int(t['fixed'])==(answer==right)
        # Rebuild both candidate pools using only the number of sites and their combined width.
        n=int(t['n'])
        w=q['width'+side]
        A=nearby(widths,('',n),w)
        B=nearby(widths,(side,n,x),w)
        assert len(A)==int(t['apart_n']) and len(B)==int(t['together_n']) and len(A|B)==int(t['candidates'])
        visible=q['L'] if right else q['R']
        a=2*count[visible+(x,) if right else (x,)+visible]+1
        b=2*count[visible]+1
        va={r:count[r] for r in A}
        vb={r:count[(x,)+r if right else r+(x,)] for r in B}
        y=q[side]
        assert ' '.join(y)==t['hidden']
        p=dict(panel=pool(t),scan=t['scan'],row=t['row'],first=t['first'],last=t['last'],x=t['x'],target=side,
            start=first,end=last,previous=int((first,last) in old) if pool(t)=='strips' else '',
            X=x,adj=adj,answer=answer,alone=base,with_adj=local,
            known_both=int(t['both']),ends_n=int(t['ends_n']),ends_both=int(t['ends_both']),available=int(t['available']))
        for k,dec in [('cut_X',base),('cut_adj',local),('cut_full',int(t['independent'])),('cut_pair',int(t['pair']))]:
            p[k]=(1+dec*(2*answer-1))/2
        if p['panel']=='strips':
            gap=(vis[t['left']],vis[t['x']])
            p.update(before=gap[0],after=gap[1],confirmed=int(gap==(('close','clear') if answer else ('clear','close'))))
        else:p.update(before='',after='',confirmed='')
        for prefix in ('','ends_'):
            choices=A|B
            if prefix:
                choices={r for r in choices if (r[0],r[-1])==(y[0],y[-1])}
                assert len(choices)==p['ends_n']
            def best(f):
                top=max((f(r) for r in choices),default=0)
                if not top or y not in choices or f(y)!=top:return 0.
                return 1/sum(f(r)==top for r in choices)
            # Check orientation and tie treatment before using saved outputs.
            for k,f in [('apart',lambda r:va.get(r,0)),('together',lambda r:vb.get(r,0)),
                        ('freq',lambda r:va.get(r,0)+vb.get(r,0)),
                        ('joint',lambda r:max(a*va.get(r,0),b*vb.get(r,0)))]:
                assert float(t[prefix+k])==best(f),(t,k)
            for k in ('freq','joint','links','neighbours','oracle'):
                p[prefix+k]=float(t[prefix+k])
            for k,dec in [('Xonly',base),('adjacent',local)]:
                pa=(1+dec*(1 if right else -1))/2
                p[prefix+k]=pa*float(t[prefix+'apart'])+(1-pa)*float(t[prefix+'together'])
            # Gap direction selected by the joint recovery model, without seeing the completion.
            m=max((va.get(r,0) for r in choices),default=0)
            l=max((vb.get(r,0) for r in choices),default=0)
            p[prefix+'X_fallback']=p[prefix+'Xonly'] if m and l else float(t[prefix+'freq'])
            p[prefix+'adj_fallback']=p[prefix+'adjacent'] if m and l else float(t[prefix+'freq'])
            p[prefix+'cut_joint']=(1+sign(a*m-b*l)*(2*int(t['fixed'])-1))/2
        yield p
    assert len(seen)==2*len(held)
def summarize(scores):
    for group,z in parts(scores,lambda t:t['panel']):
        samples=[('all',z),('both_known',[t for t in z if t['known_both']]),('ends',[t for t in z if t['ends_n']>=2]),
                 ('ends_both',[t for t in z if t['ends_both']]),
                 ('changed',[t for t in z if t['alone']!=t['with_adj']])]
        if group=='strips':
            samples+=[('new',[t for t in z if t['previous']==0]),('seen',[t for t in z if t['previous']==1]),
                      ('both_readers',[t for t in z if t['confirmed']])]
        for sample,g in samples:
            pre='ends_' if sample.startswith('ends') else ''
            for direction,d in [('both',g),*parts(g,lambda t:t['target'])]:
                for label,keyfn in [('all',None),('span',lambda t:(t['scan'],t['start'],t['end'])),
                    ('row',lambda t:(t['scan'],t['row'])),('pair',lambda t:(t['scan'],t['first'],t['last']))]:
                    sub=d if keyfn is None else [v[0] for _,v in parts(d,keyfn)]
                    if not sub:continue
                    rec=dict(panel=group,sample=sample,target=direction,dedup=label,n=len(sub))
                    for k in ('cut_full','cut_pair','cut_X','cut_adj','cut_joint','freq','Xonly','adjacent','joint','links','neighbours','oracle','X_fallback','adj_fallback'):
                        ky=k if k in ('cut_full','cut_pair','cut_X','cut_adj') else pre+k
                        rec[k]=sum(t[ky] for t in sub)
                    for k in ('Xonly','adjacent'):
                        diff=[mean(t[pre+'joint']-t[pre+k] for t in h) for _,h in parts(sub,lambda t:leaf(int(t['scan'])))]
                        rec[k+'_up']=sum(x>1e-10 for x in diff)
                        rec[k+'_down']=sum(x< -1e-10 for x in diff)
                        rec[k+'_mean']=mean(diff)
                        rec['leaves']=len(diff)
                    yield tidy(rec)

if __name__=='__main__':
    data=list(dataset(edition()))
    results=list(predict(data))
    write(HEREOUT/'trials.tsv',results)
    write(HEREOUT/'scores.tsv',list(summarize(results)))

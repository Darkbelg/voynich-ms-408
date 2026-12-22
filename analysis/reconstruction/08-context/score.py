from model import *
from collections import defaultdict
from statistics import mean

def labels(F,a,b):
    ids=set(v['id'] for v in F)
    pairs=[]
    for path in [a,b]:
        R=rows(path)
        assert len(R)==len(ids) and {r['id'] for r in R}==ids
        assert all(r['upper'] in ['Y','N','U'] and r['body'] in ['Y','N','U'] and r['reason'] for r in R)
        pairs.append({r['id']:r for r in R})
    results=[]
    for v in F:
        i=v['id']
        x,y=[p[i] for p in pairs]
        u=x['upper']+y['upper']
        body=x['body']+y['body']
        results.append(dict(id=i,group=v['group'],upper=u,body=body,target={'YY':1,'NN':0}.get(u,'')))
    return results

def score(F,P,L,D):
    verify(F,P)
    preds=defaultdict(list)
    for r in P:
        preds[r['id'],r['variant'],r['direction'],r['model']].append(float(r['prob']))
    closest={r['id'] for r in D if int(r['remove'])}
    details=[]; stats=[]; totals=[]
    for check in ['main','body','distinct','shift']:
        typ='shift' if check=='shift' else 'main'
        for d in DIR:
            for g in sorted(set(r['group'] for r in L)):
                pool=[r for r in L if r['group']==g]
                paired=[r for r in pool if all(preds[r['id'],typ,a,'Shuffle'] for a in DIR)]
                eligible=[r for r in paired if r['target']!='' and (check!='body' or r['body']=='YY') and (check!='distinct' or r['id'] not in closest)]
                record=dict(check=check,direction=d,group=g,total=len(pool),missing_donors=sum(not preds[r['id'],typ,d,'Shuffle'] for r in pool),
                            paired=len(paired),unresolved=sum(r['target']=='' for r in pool),disagree=sum(r['upper'] in ('NY','YN') for r in pool),
                            body_yes=sum(r['body']=='YY' for r in pool),scored=len(eligible),yes=sum(r['target'] for r in eligible))
                if eligible:
                    for m in MODELS:
                        vals=[]
                        for r in eligible:
                            ps=preds[r['id'],typ,d,m]
                            loss=mean((p-r['target'])**2 for p in ps)
                            details.append(dict(check=check,direction=d,id=r['id'],group=g,model=m,loss=loss))
                            vals.append(loss)
                        record[m]=mean(vals)
                    for m in MODELS:
                        record['delta_'+m]=record[m]-record['Distant']
                else:
                    for m in MODELS:record[m]=record['delta_'+m]=''
                stats.append(record)
            batch=[r for r in stats if r['check']==check and r['direction']==d and r['scored']]
            for m in MODELS:
                V=[r['delta_'+m] for r in batch]
                wins=sum(z>0 for z in V)
                n=wins+sum(z<0 for z in V)
                p=sum(math.comb(n,k) for k in range(wins,n+1))/2**n if n else 1
                totals.append(dict(check=check,direction=d,model=m,groups=len(V),sites=sum(r['scored'] for r in batch),loss=mean(r[m] for r in batch) if V else '',delta=mean(V) if V else '',wins=wins,ties=len(V)-n,losses=n-wins,p=p))
    save('groups.csv',stats)
    save('summary.csv',totals)
    if details:save('losses.csv',details)

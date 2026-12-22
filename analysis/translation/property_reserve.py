"""Evaluate the frozen screen on omitted text, grouping reserved poppy pictures together."""
from corpus import *
from itertools import permutations
def main():
    pp=pages()
    d=plants();h=herbal(pp,d)
    groups=defaultdict(list)
    for k in ('H010','H121','H009','H037','H040','H091','H122'):
        groups[d[k]['plant']].append(k)
    assert len(groups)==6
    D={k:h[k] for vv in groups.values() for k in vv}
    for k in ('H112','H051','H086','H119'):D[k]=h[k]
    for k,s,i,j in [('F153+162',178,10,19),('F198',180,1,10),('F205',180,24,28),('V38',180,19,23)]:
        D[k]=select(pp[s],lambda m:i<=m.seg<=j and m.kind=='line')
    props={r['property']:r for r in rows(HERE/'properties.tsv')}
    res=[];locs=[];totals=[]
    for mode in ('index','trial','line'):
        for strict in (True,False):
            test={k:candidates(v,mode,strict) for k,v in D.items()}
            permutations6=list(permutations(groups))
            score=[0.]*len(permutations6)
            count=0
            for r in rows(HERE/'associations.tsv'):
                if r['mode']!=mode or r['strict']!=str(int(strict)):continue
                q=tuple(r['codes'].split())
                vals={i:sum(bool(test[k].get(q)) for k in group)/len(group) for i,group in groups.items()}
                tagged={i for i in groups if props[r['property']][str(i)] in ('attested','both')}
                record=dict(property=r['property'],mode=mode,strict=int(strict),codes=r['codes'])
                for k,v in test.items():
                    locs.append(dict(**record,context=k,hits=len(v.get(q,[])),ink=' / '.join(map(addr,v.get(q,[])))))
                if not 0<len(tagged)<len(groups):continue
                count+=1
                diff=[]
                for j,perm in enumerate(permutations6):
                    a=sum(vals[y] for x,y in zip(groups,perm) if x in tagged)
                    delta=a/len(tagged)-(sum(vals.values())-a)/(len(groups)-len(tagged))
                    diff.append(delta)
                    score[j]+=delta
                res.append(dict(**record,tagged=' '.join(k for i in groups if i in tagged for k in groups[i]),
                    transfer=' '.join(k for i in groups if i in tagged for k in groups[i] if q in test[k]),
                    others=' '.join(k for i in groups if i not in tagged for k in groups[i] if q in test[k]),
                    difference=diff[0],p=sum(x>=diff[0]-1e-10 for x in diff)/len(diff)))
            p=sum(x>=score[0]-1e-10 for x in score)/len(score)
            totals.append(dict(mode=mode,strict=int(strict),topics=count,mean_contrast=score[0]/count,permutations=len(score),p=p,adjusted=min(1.,p*6)))
    for r in res:r['adjusted']=min(1.,r['p']*len(res))
    save('property-transfer.tsv',res)
    save('property-locations.tsv',locs)
    save('property-tests.tsv',totals)
if __name__=='__main__':main()

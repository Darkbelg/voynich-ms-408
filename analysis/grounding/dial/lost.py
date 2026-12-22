from dial import *
def lost(g,skip,slope):
    xs=[r['relative'] for r in g]
    ys=[r['n'] for i,r in enumerate(g) if i!=skip]
    assert all(ys)
    best=[]
    for i in range(len(xs)):
        observed=xs[:i]+xs[i+1:]
        const=st.mean(ys)-slope*st.mean(observed)
        costs=[sum((y-const-slope*x)**2 for x,y in zip(observed,ys[j:]+ys[:j])) for j in range(len(ys))]
        best.append((min(costs),i,costs.index(min(costs)),costs[0]))
    order=sorted(best)
    n=sum(v[0]<best[skip][0]-1e-8 for v in best)
    ties=sum(abs(v[0]-best[skip][0])<1e-8 for v in best)
    return dict(panel=g[0]['panel'],ring=g[0]['ring'],missing=skip+1,n=len(xs),rank=1+n,ties=ties,hit=int(n==0 and ties==1),prediction=order[0][1]+1,best=round(order[0][0],5),true_gap=round(best[skip][0],5),true_fit=round(best[skip][3],5),rotation=best[skip][2],fitted=round(st.mean(ys)+slope*(xs[skip]-st.mean(xs[:skip]+xs[skip+1:])),3),actual=g[skip]['n'],errors=' '.join('%.3f'%t[0] for t in best))
if __name__=='__main__':
    data=measure(rings130());slope=fit(data)['slope']
    gem=lost(data[3,'middle'],11,slope)
    print(gem)
    test=[lost(g,k,slope) for g in measure(rings73(force=True)).values() for k in range(len(g))]
    save('lost.tsv',[gem]+test)
    for sub in [test,[r for r in test if (r['panel'],r['ring'])!=(6,'inner')]]:
        print(len(sub),sum(r['hit'] for r in sub),sum(1/r['n'] for r in sub),sum(r['rotation']==0 and r['hit'] for r in sub),sum(abs(r['fitted']-r['actual'])<1.5 for r in sub))
    for k,g in itertools.groupby(test,lambda r:(r['panel'],r['ring'])):
        a=list(g);print(k,sum(r['hit'] for r in a),len(a))


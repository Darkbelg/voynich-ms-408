from score import *

def ridge(X,y):
    X=np.array(X,float)
    b=np.zeros(X.shape[1])
    for _ in range(60):
        p=1/(1+np.exp(-X@b))
        grad=X.T@(p-y)+b
        if np.max(np.abs(grad))<1e-9:return b.tolist()
        H=X.T@((p*(1-p))[:,None]*X)+np.eye(len(b))
        b-=np.linalg.solve(H,grad)
    raise ValueError('no convergence')

def fit(F,Y):
    V=[v for v in F if v['id'] in Y]
    y=np.array([Y[v['id']] for v in V])
    assert len(set(y))==2
    params={}
    for typ in TYPES:
        params[typ]={}
        for d in DIR:
            A=[v[typ][d] for v in V]
            res={m:ridge([design(f,m) for f in A],y) for m in MODELS[:4]}
            c=np.array([f['copy'] for f in A])
            res['Copy']=[float((y[c==k].sum()+1)/((c==k).sum()+2)) for k in [0,1]]
            params[typ][d]=res
    return params

if __name__=='__main__':
    F=json.loads(Path('features.json').read_text())
    L=labels(F,'roles/02.csv','roles/06.csv')
    save('labels.csv',L)
    Y={r['id']:r['target'] for r in L if r['target']!=''}
    P=[]
    for g in sorted(set(v['group'] for v in F)):
        params=fit([v for v in F if v['group']!=g],Y)
        P.extend(register([v for v in F if v['group']==g],params))
    verify(F,P)
    save('held-out.csv',P)
    Path('fit.json').write_text(json.dumps(fit(F,Y),indent=2))
    score(F,P,L,rows('distances.csv'))

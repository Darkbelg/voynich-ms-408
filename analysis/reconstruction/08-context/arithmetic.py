"""Audit matrix-product warnings using direct sums and an independent Cholesky solve."""
from model import *
F=json.loads(Path('features.json').read_text())
Y={r['id']:int(r['target']) for r in rows('labels.csv') if r['target']}
P=rows('held-out.csv')
verify(F,P)
observed={(r['id'],r['variant'],r['direction'],r['model'],r['donor']):float(r['prob']) for r in P}
final=json.loads(Path('fit.json').read_text())
worst=0
residual=0
deviation=0
def check(X,y):
    global residual
    X=np.array(X,float)
    b=np.zeros(X.shape[1])
    for _ in range(50):
        p=1/(1+np.exp(-(X*b).sum(1)))
        g=((p-y)[:,None]*X).sum(0)+b
        if abs(g).max()<1e-11:
            residual=max(residual,abs(g).max())
            return b
        H=np.einsum('ij,ik,i->jk',X,X,p*(1-p),optimize=False)+np.eye(len(b))
        A=np.linalg.cholesky(H)
        b-=np.linalg.solve(A.T,np.linalg.solve(A,g))
    raise RuntimeError('stationarity')
with np.errstate(all='raise'):
    for g in sorted(set(v['group'] for v in F))+[None]:
        train=[v for v in F if v['group']!=g and v['id'] in Y]
        y=np.array([Y[v['id']] for v in train])
        fit={}
        for typ in TYPES:
            fit[typ]={}
            for d in DIR:
                a=[v[typ][d] for v in train]
                b={m:check([design(f,m) for f in a],y) for m in MODELS[:4]}
                b['Copy']=[(1+sum(t for t,f in zip(y,a) if f['copy']==k))/(2+sum(f['copy']==k for f in a)) for k in [0,1]]
                fit[typ][d]=b
                if g is None:
                    for m,x in b.items():deviation=max(deviation,abs(np.array(x)-final[typ][d][m]).max())
        for r in register([v for v in F if v['group']==g],fit):
            key=r['id'],r['variant'],r['direction'],r['model'],r['donor']
            worst=max(worst,abs(observed.pop(key)-r['prob']))
assert not observed and worst<1e-8 and deviation<1e-8
print('Predictions checked',len(P),'max absolute discrepancy',worst,'max final coefficient discrepancy',deviation,'max audit gradient',residual)

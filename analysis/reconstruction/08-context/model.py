"""Pure prediction, no fitting or target access."""
from features import *
DIR=['inc','dec']
TYPES=['main','shift']
MODELS=['Base','Local','Layout','Distant','Copy','Shuffle']

def design(f,m,donor=None):
    if m=='Base':return [1]
    if m=='Local':return [1]+f['local']
    if m=='Layout':return [1]+f['local']+f['layout']
    return [1]+f['local']+f['layout']+(donor or f)['far']

def predict(f,m,coefs,donor=None):
    if m=='Copy':return coefs[m][f['copy']]
    z=np.dot(design(f,m,donor),coefs['Distant' if donor else m])
    return 1/(1+math.exp(-z))

def register(V,fit):
    out=[]
    for typ in TYPES:
        for d in DIR:
            for v in V:
                f=v[typ][d]
                params=fit[typ][d]
                base=dict(id=v['id'],variant=typ,direction=d)
                for m in MODELS[:-1]:
                    out.append(dict(**base,model=m,donor='-',prob=predict(f,m,params)))
                for t in V:
                    if t['group']==v['group'] and t['id']!=v['id'] and t[typ][d]['copy']==f['copy']:
                        out.append(dict(**base,model='Shuffle',donor=t['id'],prob=predict(f,'Shuffle',params,t[typ][d])))
    return out

def verify(V,P):
    assert len(V)==len(set(t['id'] for t in V))
    expected=set()
    for v in V:
        for typ in TYPES:
            for d in DIR:
                prefix=(v['id'],typ,d)
                expected.update((*prefix,m,'-') for m in MODELS[:-1])
                expected.update((*prefix,'Shuffle',t['id']) for t in V if t['group']==v['group'] and v['id']!=t['id'] and v[typ][d]['copy']==t[typ][d]['copy'])
    for r in P:
        assert 0<=float(r['prob'])<=1
        expected.remove(tuple(r[k] for k in ('id','variant','direction','model','donor')))
    assert not expected

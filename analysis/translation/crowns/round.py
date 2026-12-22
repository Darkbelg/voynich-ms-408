"""Follow the second four-group correspondence and test the shared last group."""
from coil import *
T=('G87','G3','G57','G54')
X=('G4','G296','G75')
R={'a':('G2','G296','G87','G3','G296','G296','G75'),
    'b':('G2','G87','G3','G296','G296','G75'),'c':('G2','G296','G75'),'d':('G2','G3','G296','G75'),
    'cross':X,'ring':T,'name':('G87','G7a','G2','G87','G63')}
def study(pp):
    cs=contexts(pp)
    dr=plants()
    F={r['id']:set(map(int,r['words'].split())) for r in rows(HERE/'labels/register.tsv') if (r['scan']=='178' or r['id'] in ['F042','F117']) and r['words']}
    for k,W in F.items():cs[k]=select(pp[int(dr[k]['scan'])],lambda m:m.word in W)
    for r in rows(HERE/'contexts.tsv'):
        if r['context'] in ['177/0','162/3']:
            ws=set(map(int,r['words'].split()))
            cs[r['context']]=select(pp[int(r['scan'])],lambda m:m.word in ws and m.kind=='line')
    label={word(sum(cs[k],[])):k for k in F if clean(sum(cs[k],[]))}
    assert label[R['name']]=='F133'
    props={r['property']:r for r in rows(HERE/'properties.tsv') if r['property'] in ['seed','leaf','poultice','plaster']}
    tabs=[];pieces=[];look=[];edges=[];neighbours=[]
    for mode in ['index','trial','line']:
        q={v:k for k,v in R.items()}
        for k,ll in cs.items():
            n=Counter()
            for u,a,b in locate(ll,q,mode):
                name=q[word(u)]
                if clean(u):n[name]+=1
                pieces.append(dict(mode=mode,name=name,left=a,right=b,**coord(k,u,'tips')))
            if k.startswith('H'):
                for u,a,b in locate(ll,label,mode):
                    look.append(dict(mode=mode,caption=label[word(u)],**coord(k,u,'tips')))
            if mode=='line':
                for u,a,b in locate(ll,[X+T,T+A],mode):
                    if clean(u):n['pair' if word(u)==X+T else 'next']+=1
            else:
                for l in ll:
                    U=list(units([l],mode))
                    for a,b in zip(U,U[1:]):
                        if not clean(a+b):continue
                        if (word(a),word(b))==(X,T):n['pair']+=1
                        if (word(a),word(b))==(T,A):n['next']+=1
            flags={name:r.get(str(dr.get(k,{}).get('plant','')),'') for name,r in props.items()}
            tabs.append(dict(mode=mode,place=k,**flags,**{j:n[j] for j in list(R)+['pair','next']}))
        if mode=='line':continue
        for s,ll in pp.items():
            for l in ll:
                U=list(units([l],mode))
                if len(U)<2:continue
                if len(U[0])>=3 and clean(U[0]+U[-1]) and word(U[0])==word(U[-1]):
                    edges.append(dict(mode=mode,kind=l[0].kind,groups=len(U),first=addr(U[0]),last=addr(U[-1]),key=string(word(U[0])),**location(l)))
                for i,u in enumerate(U):
                    if word(u)!=T:continue
                    neighbours.append(dict(mode=mode,kind=l[0].kind,before2=side(U,i-2),before=side(U,i-1),after=side(U,i+1),after2=side(U,i+2),**location(u)))
    put('contexts',tabs);put('units',pieces);put('label',look);put('ends',edges);put('near',neighbours)
if __name__=='__main__':study(pages())

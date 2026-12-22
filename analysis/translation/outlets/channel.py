"""Spatial alignment, retaining the line before the channel and all reported readings."""
from contrast import *
def main(pp):
    align=[];terms=[];sites=[];diag=[]
    cp=caption_list(pp)
    tub={u[0].word:code(u) for u in cp[149] if u[0].seg==101}
    assert len(tub)==2
    for mode in ('index','trial'):
        for s,ll in pp.items():
            prior={}
            for l in ll:
                z=code(l)
                for k,v in tub.items():
                    for i in range(len(z)-len(v)+1):
                        if z[i:i+len(v)]!=v:continue
                        t=l[i:i+len(v)]
                        if mode=='index':sites.append(dict(caption=k,standalone=int(t[0].before and t[-1].after),**loc(t)))
                if l[0].kind!='line':continue
                U=list(units([l],mode))
                w=[code(u) if ok(u) else () for u in U]
                for i,q in enumerate(w):
                    if q not in (arch,oval) or i+1>=len(w) or unraised(w[i+1])!=short:continue
                    for j,t in enumerate(w):
                        if t!=E:continue
                        a,b=sorted((i,j))
                        terms.append(dict(mode=mode,opening=q[-2],bar=w[i+1][0],first=j+1,second=i+1,
                            gap=abs(i-j)-(1 if j<i else 2),middle=' / '.join(string(x) for x in w[a+(1 if j<i else 2):b]),
                            **loc(sum(U[a:max(i+2,j+1)],[]))))
                if s==149 and 8<=l[0].line<=14:
                    for j,g in enumerate(U):
                        diag.append(dict(mode=mode,slot=j+1,**loc(g)))
                for opt in ('tips','bar'):
                    curr=w if opt=='tips' else [unraised(q) for q in w]
                    key=l[0].line
                    if (opt,key-2) in prior:
                        X,prev=prior[opt,key-2]
                        ix=[i for i,(a,b) in enumerate(zip(curr,prev)) if a==b and len(a)>=4]
                        if len(ix)>=3 and sum(len(curr[i]) for i in ix)>=15 and any(i+1 in ix for i in ix):
                            align.append(dict(mode=mode,style=opt,scan=s,line=key-2,slots=string(str(i+1) for i in ix),
                                forms=' / '.join(string(curr[i]) for i in ix),above=' / '.join(addr(X[i]) for i in ix),below=' / '.join(addr(U[i]) for i in ix),
                                boxes=' / '.join(boxes(A[i]) for A in [X,U] for i in ix)))
                    prior[opt,key]=U,curr
    put('aligned',align);put('channel',sites);put('channel-ink',diag);put('in-line',terms)
if __name__=='__main__':main(pages())

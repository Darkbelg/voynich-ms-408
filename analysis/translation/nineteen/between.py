"""Cup contrasts on either side of one whole group."""
from powder import *
from math import comb
def test(counts):
    # Reassign middles within each scan without replacement conditional on original flanks.
    dist=[1.]
    for n,a,b in counts:
        if not (a*b):continue
        L=max(0,b+a-n);U=min(a,b);den=comb(n,b)
        probs=[comb(a,i)*comb(n-a,b-i)/den if i>=L else 0 for i in range(U+1)]
        out=[0.]*(len(dist)+U)
        for i,p in enumerate(dist):
            for j,q in enumerate(probs):out[i+j]+=p*q
        dist=out
    return dist
def skeleton(w):
    if len(w)<2 or w[0]=='G296' or w[-1]=='G296':return None
    if 'G296' in w:
        i=w.index('G296');j=i+w.count('G296')
        if w[i:j]!=('G296',)*(j-i):return None
        return w[:i]+w[j:],i,j-i
    return w,0,0
def similar(a,b):
    x=skeleton(a);y=skeleton(b)
    if not x or not y or x[0]!=y[0] or x[1] and y[1] and x[1]!=y[1] or not x[1] and not y[1]:return None
    return x[0],x[2],y[2]
def main():
    pp=pages()
    h=sample(pp)
    ss=defaultdict(list)
    for r in rows(HERE.parent/'sentences/intervals.tsv'):
        if r['rule']=='excess':
            s=int(r['scan'])
            ss[s,r['start']]=[l for l in pp[s] if l[0].kind=='line' and int(r['start'])<=l[0].line<=int(r['end'])]
    examples=[];scores=[];selected=[];adjacent=[];other=[];heads=[]
    for mode,style in product(('index','trial'),('strict','tips')):
        meta=dict(mode=mode,style=style)
        def fix(w):return tuple('G3' if style=='tips' and x in ('G3a','G3b','G3u') else x for x in w)
        def word(u):return encode(u,style) if clean(u) else ()
        focal=fix(('G87','G3a','G13.2'))
        terms={fix(q) for q in product(('G87',),('G3','G3a','G3b','G3u'),('G13.2','G13.1'))}
        terms.update(w[1:] for w in list(terms))
        terms.update([fix(tuple('G87 G3a G296 G8 G8 G9'.split())),fix(tuple('G87 G3a G296 G8 G8 G9a'.split()))])
        triples=[];ordered=Counter()
        terms.update((k,'G296','G13.2') for k in ('G3','G3a','G3b','G3u'))
        for s,ll in pp.items():
            for l in ll:
                us=list(units([l],mode))
                z=list(map(word,us))
                for i,(mid,right) in enumerate(zip(z,z[1:])):
                    if mid and right:ordered[mid,right]+=1
                    if i==0 or not mid or not right or not z[i-1]:continue
                    left=z[i-1];change=similar(left,right)
                    qualifies=bool(change and abs(change[1]-change[2])==1)
                    triples.append((s,mid,qualifies))
                    if not change:continue
                    stem,p,q=change
                    val=dict(**meta,stem=string(stem),left=p,right=q,delta=q-p,middle=string(mid),focus=int(mid in terms),
                             double=int(i+2<len(z) and z[i+2]==right),**location(sum(us[i-1:i+2],[])))
                    examples.append(val)
                    if mid in terms:
                        selected.append(val)
                        adjacent.append(dict(**meta,scan=s,first=us[i-1][0].ink,one=left,two=right))
        for r in adjacent:
            if r['mode']!=mode or r['style']!=style:continue
            a=r['one'];b=r['two'];r.update(forward=ordered[a,b],reverse=ordered[b,a],one=string(a),two=string(b))
        for area in ('elsewhere','star','196'):
            def keep(s):return s!=196 if area=='elsewhere' else s==196 if area=='196' else (183<=s<=205 and s!=196)
            total=Counter();middle=defaultdict(Counter);good=Counter();hits=Counter()
            for s,m,q in triples:
                if not keep(s):continue
                total[s]+=1;middle[m][s]+=1
                if q:good[s]+=1;hits[m]+=1
            targets=terms|{m for m,x in middle.items() if sum(x.values())>=20}
            for m in sorted(targets):
                inputs=[(total[s],good[s],b) for s,b in middle[m].items()]
                n=sum(c for a,b,c in inputs);x=hits[m];dist=test(inputs)
                prob=sum(dist[x:])
                scores.append(dict(**meta,area=area,middle=string(m),chosen=int(m in terms),n=n,hits=x,
                   expected=round(sum(b*c/a for a,b,c in inputs),6),probability=round(prob,8),
                   adjusted=round(min(1.,prob*len(targets)*12),8),compared=len(targets)))
        fern=tuple('G87 G3 G296 G296 G87 G63'.split())
        mint=tuple('G2 G296 G296 G64 G75'.split())
        def companions(us,key,order):
            z=list(map(word,us))
            for i,w in enumerate(z):
                if w!=fern:continue
                lead=[t for t,q in enumerate(z) if q==mint];last=[t for t,q in enumerate(z) if q==focal]
                other.append(dict(**meta,place=key,section=order,mint=string(str(t-i) for t in lead),
                    last=string(str(t-i) for t in last),both=int(bool(lead and last)),
                    prior=string(z[i-1]) if i else '',next=string(z[i+1]) if i+1<len(z) else '',**location(us[i])))
        for (s,start),vv in ss.items():
            if s!=196:companions(list(units(vv,mode)),str(s)+'-'+start,'star')
        for k,vv in h.items():
            if k not in (A,B):companions(list(units(vv,mode)),k,'leaf')
        for k in ('H004','H040','H072','181/0','177/0'):
            for l in h[k]:
                us=list(units([l],mode))
                for i,u in enumerate(us):
                    if word(u) not in (mint,focal,fern,('G13.2',)):continue
                    heads.append(dict(**meta,place=k,query=string(word(u)),prior=string(word(us[i-1])) if i else '',
                            following=string(word(us[i+1])) if i+1<len(us) else '',**location(u)))
    for k,t in [('flanks',examples),('operators',scores),('middle',selected),('no-middle',adjacent),('fern',other),('fern-next',heads)]:savefile(k,t)
if __name__=='__main__':main()

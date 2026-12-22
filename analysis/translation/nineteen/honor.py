"""Test one common marker beside different planet names."""
from rings import *
dom={**houses,'Mars':['Aries','Scorpio'],'Saturn':['Aquarius','Capricorn']}
opposite={p:Z[(Z.index(z)+6)%12] for p,z in exalted.items()}
def distinct(pairs,used=()):
    if not pairs:return len(used)
    p=min(a for a,w in pairs)
    rest={(a,w) for a,w in pairs if a!=p}
    m=distinct(rest,used)
    for a,w in pairs:
        if a==p and w not in used:m=max(m,distinct(rest,used+(w,)))
    return m
def main():
    T,_,F=library()
    f={k:T['ring'+k] for k in F}
    predicted={p:tuple(a.split()) for p,a in [
        ('Venus','G87 G3 G296 G296 G87 G63'),('Moon','G87 G3 G296 G296 G87 G63'),
        ('Jupiter','G87 G3 G296 G296 G64 G75')]}
    scores=[];sites=[];refs=[];best=[]
    for mode,style in product(['index','trial'],['strict','tips','pooled']):
        fields=dict(mode=mode,style=style)
        V=defaultdict(set)
        near=defaultdict(set)
        for k,ll in f.items():
            for l in ll:
                us=list(units([l],mode))
                z=[encode(u,style) if clean(u) else () for u in us]
                for i,w in enumerate(z):
                    if len(w)<3:continue
                    V[k].add(w)
                    for n,d in [(-1,'before'),(1,'after')]:
                        j=(i+n)%len(z)
                        adj=z[j]
                        if w in predicted.values():
                            sites.append(dict(**fields,folio=k,sign=F[k],side=d,other=string(adj),other_id=addr(us[j]),**location(us[i])))
                        if not adj:continue
                        for size in (0,1,2):
                            if size>len(adj):continue
                            near[k,w,d,size].add(adj if size==0 else adj[-size:] if n<0 else adj[:size])
        for offset,step in product(range(len(signs)),[1,-1]):
            # Rotate/reverse the surviving ten signs, keeping both split wheels together.
            wheel={s:{k for k,t in F.items() if t==signs[(offset+step*signs.index(s))%len(signs)]} for s in signs}
            current=not offset and step==1
            targets={}
            for p in P:
                bodies=dict(house=dom[p],honor=[exalted[p]],fall=[opposite[p]])
                for b,s in bodies.items():targets[p,b]=sorted({k for a in s if a in wheel for k in wheel[a]})
            for plus in (False,True):
                alternatives={}
                for p in P:
                    keys=targets[p,'house']+targets[p,'honor']+(targets[p,'fall'] if plus else [])
                    v=set.intersection(*(V[k] for k in keys))
                    alternatives[p]=v
                    if current:
                        refs.append(dict(**fields,fall=int(plus),planet=p,where=string(sorted(set(keys))),n=len(v),
                             given=int(predicted[p] in v) if p in predicted else '',terms=' | '.join(string(w) for w in sorted(v))))
                for side,size,role in product(['before','after'],(0,1,2),['house','honor','fall']):
                    if role=='fall' and not plus:continue
                    markers=defaultdict(set);fixed=defaultdict(set)
                    for p,words in alternatives.items():
                        keys=targets[p,role]
                        if not keys or p=='Saturn':continue
                        for w in words:
                            for q in set.intersection(*(near[k,w,side,size] for k in keys)):
                                markers[q].add((p,w))
                                if predicted.get(p)==w:fixed[q].add((p,w))
                    context=dict(**fields,fall=int(plus),role=role,side=side,size=size)
                    stats={}
                    for label,values in [('fixed',fixed),('any',markers)]:
                        stats[label]=max(map(distinct,values.values()),default=0)
                        if current:
                            for q,ti in sorted(values.items()):
                                if label=='fixed' or distinct(ti)>=2:
                                    best.append(dict(**context,kind=label,mark=string(q),n=distinct(ti),
                                      matches=' | '.join(p+' '+string(w) for p,w in sorted(ti))))
                    scores.append(dict(**context,offset=offset,step=step,primary=int(current),**stats))
    savefile('honor',refs)
    savefile('honor-markers',best)
    savefile('honor-sites',sites)
    savefile('honor-order',scores)
if __name__=='__main__':main()

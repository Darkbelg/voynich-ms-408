"""An out-of-sample test of the apparent Venus distribution, plus the old ring comparisons."""
from powder import *
from itertools import combinations
exalted=dict(Moon='Taurus',Sun='Aries',Mercury='Virgo',Venus='Pisces',
             Mars='Capricorn',Jupiter='Cancer',Saturn='Libra')
def main():
    pp=pages()
    h=sample(pp)
    h['F165']=h[A] # the text panel, not an individual caption
    T,_,F=library()
    f={k:T['ring'+k] for k in F}
    signs_for={p:{k for k in F if F[k] in houses[p]+[exalted[p]]} for p in P}
    required={p:sorted(v) for p,v in signs_for.items()}
    y={k:ts for k,ts in T.items() if k.startswith(('121','130','face','paragraph'))}
    master=tuple('G87 G3 G296 G296 G87 G63'.split())
    pool=['Venus','Mercury','Jupiter','Moon','Sun']
    terms=[];controls=[];out=[];shared=[];score=[];plantsites=[];families=[];full=[]
    for mode,style in product(['index','trial'],styles):
        meta=dict(mode=mode,style=style)
        def vocab(ll):
            return {encode(u,style) for u in units(ll,mode) if len(u)>=3 and clean(u)}
        vocabularies={k:vocab(ll) for k,ll in f.items()}
        words=set.union(*vocabularies.values())
        positions={w:{k for k,v in vocabularies.items() if w in v} for w in words}
        glyphs={k:set() for k in y}
        for k,ll in y.items():
            for w,*_ in matches(ll,style,words):
                glyphs[k].add(w)
        herbs={k:vocab(ll) for k,ll in h.items() if k in want+sum(plants_for.values(),[])}
        parts={k:{w for w,*_ in matches(h[k],style,words)} for k in herbs}
        for k in herbs:
            plantsites.append(dict(**meta,name=k,full=int(master in herbs[k]),inside=int(master in parts[k])))
        pair={k for k in f if F[k]=='Taurus'}
        assert len(pair)==2
        for n in [3,5,6]:
            common={w for w in words if len(w)>=n and positions[w]>=pair}
            for a,b in combinations(sorted(k for k in f if F[k] not in ('Taurus','Aries')),2):
                valid=[w for w in common if positions[w]>={a,b}]
                controls.append(dict(**meta,minimum=n,a=F[a],b=F[b],bulls=len(common),score=len(valid),
                   hits=' | '.join(string(w) for w in sorted(valid))))
            matrix=defaultdict(set)
            for p,keys in signs_for.items():
                strong=0
                for w,z in sorted(positions.items()):
                    if len(w)<n or not z>=keys:continue
                    other=[q for q,qq in signs_for.items() if q!=p and z>=qq]
                    distinct=not other
                    if distinct:strong+=1
                    seen=[k for k,v in glyphs.items() if w in v]
                    fronts=[k for k in herbs if w in herbs[k]]
                    possible=[k for k in herbs if w in parts[k]]
                    if n==3:
                        terms.append(dict(**meta,body=p,required=string(required[p]),word=string(w),length=len(w),
                            elsewhere=string(sorted(z-keys)),other=string(sorted(other)),exact=int(z==keys),
                            corners=string(seen),herbs=string(fronts),within=string(possible)))
                    for target in pool:
                        a=int('121'+target in seen);b=int('130'+target in seen)
                        hs=plants_for[target]
                        for test,ok in [('one',a or b),('both',a and b),('all_plants',all(k in possible for k in hs)),
                          ('any_plant',any(k in possible for k in hs)),('both_sources',(a or b) and any(k in possible for k in hs))]:
                            if ok:matrix[p,test].add(target)
                valid=[w for w,z in positions.items() if len(w)>=n and z>=keys]
                out.append(dict(**meta,minimum=n,body=p,wheels=string(required[p]),n=len(valid),
                        distinct=strong,exact=sum(positions[w]==keys for w in valid),master=int(master in valid)))
            for test in ('one','both','all_plants','any_plant','both_sources'):
                def value(order):return sum(q in matrix[p,test] for p,q in zip(pool,order))
                a=value(pool)
                null=list(map(value,permutations(pool)))
                score.append(dict(**meta,minimum=n,test=test,n=a,ge=sum(v>=a for v in null),trials=len(null),
                    maximum=max(null),passed=string(p for p in pool if p in matrix[p,test])))
        if style=='expanded':continue
        family={'none':(), 'one':('G296',),'two':('G296','G296'),'three':('G296',)*3,'bar':('G2',)}
        q={('G87','G3')+a+('G87','G63'):k for k,a in family.items()}
        for s,ll in pp.items():
            for l in ll:
                circle=l[0].kind=='ring'
                us=list(units([l],mode))
                z=[encode(u,style) if clean(u) else () for u in us]
                for i,(w,u) in enumerate(zip(z,us)):
                    arch=('G13',) if style=='pooled' else ('G13.2',)
                    linked=w[-1:]==arch
                    name=q.get(w[:-1] if linked else w)
                    if not name:continue
                    if linked:ending='joined'
                    elif (circle or i+1<len(us)) and z[(i+1)%len(us)]==arch:ending='separate'
                    else:ending='none'
                    leaf=next((k for k in f if any(j[0].ink==l[0].ink for j in f[k])),'') if circle else ''
                    v=u if ending!='separate' else u+us[(i+1)%len(us)]
                    families.append(dict(**meta,name=name,ending=ending,folio=leaf,sign=F.get(leaf,''),kind=l[0].kind,
                      before=string(z[i-1]) if i or circle else '',
                      following=string(z[(i+1)%len(us)]) if i+1<len(us) or circle else '',**location(v)))
    for k,v in [('planet-words',terms),('planet-counts',out),('planet-controls',controls),('planet-transfer',score),
                ('planet-herbs',plantsites),('arc-family',families)]:savefile(k,v)
if __name__=='__main__':main()

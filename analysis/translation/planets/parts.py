"""Directional order and competing complaint tests in the planetary paragraphs."""
from herbs import *
from properties import prob
def fragments(ll,mode,strict,expand):
    for r,l in enumerate(ll):
        for u in units([l],mode if mode in ('index','trial') else 'line'):
            v=[(c,m,i) for i,m in enumerate(u) for c in form([m],strict,expand)]
            if mode in ('index','trial'):
                if clean(u):yield tuple(x[0] for x in v),(r,l.index(u[0]),l.index(u[-1])),u
                continue
            for i,(c,m,a) in enumerate(v):
                for j in ([i] if mode=='one' else range(i+1,min(i+6,len(v)))):
                    w=u[a:v[j][2]+1]
                    if clean(w):yield tuple(q for q,_,_ in v[i:j+1]),(r,i,j),w
def main():
    use,small,L,paras=details()
    h,t,bands,L=data()
    inside=defaultdict(list)
    for field,who,ll,*_ in targets(L,bands):
        if field=='face':
            for l in ll:inside[who(l[0])].append(l)
    areas={'prose':paras,'captions':{p:[L[121,p]] for p in P},'inside':inside,
        'combined':{p:paras[p]+[L[121,p]]+inside[p] for p in P}}
    splits=list(combinations(PLAN,3))
    scores=[];terms=[];specific=[];pairs=[]
    for (area,pages1),mode,strict,expand in product(areas.items(),['index','trial','window','one'],[1,0],[0,1]):
        meta=dict(area=area,mode=mode,strict=strict,expanded=expand)
        where=defaultdict(dict)
        for p in PLAN:
            for w,x,u in fragments(pages1[p],mode,strict,expand):
                where[w].setdefault(p,(x,u))
        common={w:v for w,v in where.items() if len(v)>=2}
        stats=Counter()
        patterns={}
        for a,b in permutations(common,2):
            A=common[a];B=common[b]
            def side(p):
                if p not in A or p not in B:return '-'
                (i,j,k),_=A[p];(r,s,t),_=B[p]
                return '1' if (i,k)<(r,s) else '2' if (r,t)<(i,j) else '-'
            order=''.join(side(p) for p in PLAN)
            if '1' not in order or '2' not in order:continue
            if order not in patterns:patterns[order]=(a,b)
            stats[order]+=1
        def score(S):
            correct=''.join('1' if p in S else '2' for p in PLAN)
            return max([(sum(a==b for a,b in zip(w,correct)),7-w.count('-'),w) for w in patterns]+[(0,0,'')])
        top=score(PLAN[:3])
        a,b=patterns.get(top[2],((),()))
        controls=[score(s)[:2] for s in splits]
        scores.append(dict(**meta,different=len(where),in_all=sum(len(x)==7 for x in where.values()),hits=top[0],places=top[1],
                       pattern=top[2],juice=string(a),root=string(b),ge=sum(x>=top[:2] for x in controls),trials=len(controls)))
        for w,(x,y) in sorted(patterns.items()):
            pairs.append(dict(**meta,pattern=w,n=stats[w],juice=string(x),root=string(y)))
        for tag,S in [('scrofula',['Moon','Mercury','Venus']),('honey',['Jupiter','Venus']),('including_eye',['Moon','Jupiter','Venus']),('both',['Mars','Venus'])]:
            matches={w for w in common if set(S)<=common[w].keys()}
            exclusive={w for w in matches if len(common[w])==len(S)}
            controls=[sum(set(q)==set(V) for V in common.values()) for q in combinations(PLAN,len(S))]
            specific.append(dict(**meta,name=tag,shared=len(matches),only=len(exclusive),trials=len(controls),ge=sum(x>=len(exclusive) for x in controls),
                  unique='|'.join(sorted(map(string,exclusive))),terms='|'.join(sorted(map(string,matches)))))
        for w,V in sorted(common.items()):
            if len(V)<5 and not all(p in V for p in ['Mars','Venus']) and not all(p in V for p in ['Mercury','Moon','Venus']):continue
            for p,(x,u) in V.items():terms.append(dict(**meta,term=string(w),planet=p,**location(u)))
    tests=[];ink=[];compare=[]
    strata=list(rows(HERE/'strata.tsv'))
    groups={r['plant']:r['stratum'] for r in strata if r['plant'] not in {'25','2','3','52'}}
    names={r['id']:r['plant'] for r in strata}
    M=list(rows(HERE/'properties.tsv'))
    categories={'seed':['seed'],'semen':['increase semen','decrease semen'],'sexual':['sexual desire','decrease sexual desire'],
                'fertility':['fertility','infertility','impair fertility','conception','promote conception','prevent conception']}
    candidates=['G296 G87 G64 G75','G87 G64 G75','G296 G87 G64','G87 G64']
    for code in candidates:
        w=tuple(code.split())
        hits=defaultdict(set)
        for k,ll in {**h,**paras}.items():
            for z,u,i,*_ in occur(ll,{w},1,False):
                a={mode:int(any(u==v for v in units(ll,mode))) for mode in ('index','trial')}
                ink.append(dict(query=code,context=k,previous=next((l[i-1].strict for l in ll if i and u[0] in l),''),**a,**location(u)))
                for mode in ('index','trial','window'):
                    if mode=='window' or a[mode]:hits[mode].add(k)
        for mode in ('index','trial','window'):
            H=hits[mode]
            compare.append(dict(query=code,mode=mode,large=len(H&h.keys()),plants=string(k for k in ['H004','H040','H047','H072','H132'] if k in H),
              planets=string(p for p in PLAN if p in H),other=string(p for p in paras if p not in PLAN and p in H)))
            selected={names[k] for k in H if k in names and names[k] in groups}
            for cat,tags in categories.items():
                target={i for i in groups if any(r['property'] in tags and r[i] in ('both','attested') for r in M)}
                strata1=[{i for i in groups if groups[i]==g} for g in sorted(set(groups.values()))]
                params=tuple((len(S),len(S&target),len(S&selected)) for S in strata1)
                n=len(selected&target)
                tests.append(dict(query=code,mode=mode,tag=cat,total=len(groups),documented=len(target),hits=len(selected),shared=n,plants=string(sorted(selected&target)),p=prob(params,n)))
    for r in tests:r['adjusted']=min(1,r['p']*len(tests))
    for f,items in [('direction',scores),('specific',specific),('common',terms),('patterns',pairs),('reproduction',tests),('windows',ink),('comparisons',compare)]:
        save(D/(f+'.tsv'),items)
if __name__=='__main__':main()

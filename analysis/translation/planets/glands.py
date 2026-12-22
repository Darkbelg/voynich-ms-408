"""Test the historical scrofula triple and the choice of divisions, drawing and tip."""
from parts import *
from near import sectors
from orders import whole
triples=['G75 G3 G87','G75 G3','G3 G87']
def main():
    use,small,L,paras=details()
    h,t,bands,L=data()
    pp=pages()
    info={r['id']:r for r in rows(HERE/'drawings.tsv')}
    panels={r['context']:r for r in rows(HERE/'contexts.tsv')}
    controls=[];results=[];sites=[];sensitivity=[]
    inside=defaultdict(list)
    for field,who,ll,*_ in targets(L,bands):
        if field=='face':
            for l in ll:inside[who(l[0])].append(l)
    areas={'prose':paras,'combined':{p:paras[p]+([L[121,p]] if p in PLAN else [])+inside[p] for p in sectors}}
    for name,pages1 in areas.items():
        for n in (2,3):
            loc={k:{w for w,_,_ in fragments(ll,'window',1,0) if len(w)==n} for k,ll in pages1.items()}
            for pool in [sectors,PLAN]:
                for q in combinations(pool,3):
                    pos=sorted(map(sectors.index,q))
                    gaps=sorted([pos[1]-pos[0],pos[2]-pos[1],pos[0]+12-pos[2]])
                    words=set.intersection(*(loc[k] for k in q))
                    unique=words-set.union(*(loc[k] for k in pool if k not in q))
                    controls.append(dict(area=name,n=n,sample=len(pool),where=string(q),target=int(set(q)=={'Moon','Mercury','Venus'}),
                       span=12-max(gaps),dist=string(map(str,gaps)),count=len(words),only=len(unique),
                       terms='|'.join(sorted(map(string,unique))),shared='|'.join(sorted(map(string,words)))))
    p=D/'selection.tsv'
    all_ids={r['plant'] for r in rows(p)}
    extra={r['plant'] for r in rows(p) if r['use']=='primary'}
    covered=herbal(pp,plants())
    covered.update({k:v for k,v in use.items() if k.startswith('F')})
    for k,r in info.items():
        if not k.startswith('F') or r['plant'] not in all_ids:continue
        panel=panels[r['context']]
        words=set(map(int,panel['words'].split()))
        covered[k]=[l for l in select(pp[int(r['scan'])],lambda m:m.word in words) if l[0].kind=='line']
        if k in small:covered['label'+k]=small[k]
    covered['labelF173']=small['F173']
    covered.update(areas['combined'])
    strata=list(rows(HERE/'strata.tsv'))
    groups={r['plant']:r['stratum'] for r in strata if r['plant'] not in {'25','2','3'}}
    mapped={r['id']:r['plant'] for r in strata}
    pool=set(groups)&extra
    for code in triples+['G75 G3 G87 G13','G75 G3 G87 G64 G75']:
        w=tuple(code.split())
        hits=defaultdict(set)
        for k,ll in covered.items():
            for l in ll:
                z=seq(l,False)
                for i in range(len(l)-len(w)+1):
                    j=i+len(w)
                    if z[i:j]!=w or not clean(l[i:j]):continue
                    u=l[i:j];tip=next(m.strict for m in u if m.base=='G3')
                    tests=dict(index=whole(l,i,j,'index'),trial=whole(l,i,j,'trial'),opening=int(not i or l[i-1].after),window=1)
                    sites.append(dict(context=k,query=code,tip=tip,following=string(seq(l[j:j+5])),**tests,**location(u)))
                    for mode,value in tests.items():
                        if value:
                            for t in (tip,'any'):hits[mode,t].add(k)
        for mode,tip in product(('index','trial','opening','window'),('any','G3','G3a','G3b','G3u')):
            S=hits[mode,tip]
            part={mapped[k] for k in S if k in mapped and mapped[k] in groups}
            bins=[{i for i in groups if groups[i]==g} for g in sorted(set(groups.values()))]
            params=tuple((len(b),len(b&pool),len(b&part)) for b in bins)
            adj=prob(params,len(pool&part))
            r=dict(query=code,mode=mode,tip=tip,large=len(S&h.keys()),anchors=string(k for k in ['H004','H040','F150','F173','labelF173'] if k in S),
                sectors=string(k for k in sectors if k in S),sample=len(groups),documented=len(pool),hits=len(part),shared=len(pool&part),
                plants=string(sorted(pool&part)),p=adj,adjusted=min(1.,adj*12) if tip=='any' and code in triples else '')
            (results if tip=='any' else sensitivity).append(r)
    for f,items in [('glands',results),('tips',sensitivity),('distances',controls),('sites',sites)]:
        save(D/(f+'.tsv'),items)
if __name__=='__main__':main()

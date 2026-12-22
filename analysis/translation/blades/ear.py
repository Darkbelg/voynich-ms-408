from primrose import *
milk=('G63','G57','G63')
eight=tuple('G3 G296 G87 G54 G64 G57 G8 G63'.split())
other=tuple('G296 G75 G1 G87 G3 G296 G87 G64'.split())
doses={'milk':milk,'eight':eight,'other':other}
def order(pp):
    gaps=[];counts=[];near=[];rivals=[]
    for mode in ['index','trial']:
        hits=Counter();bases=Counter();together=Counter()
        for s,ll in pp.items():
            previous=[]
            for l in ll:
                if l[0].kind!='line':
                    previous=[];continue
                batch=list(units([l],mode))
                if previous and previous[0][0].line+1!=l[0].line:previous=[]
                U0=previous+batch
                tags=[word(u) if clean(u) else None for u in U0]
                for i in range(len(previous),len(U0)):
                    u=U0[i];a=tags[i]
                    if not a:continue
                    if a==milk:hits['first']+=1
                    if len(a)==1 and a[0].startswith('G13.'):
                        end=i+1<len(U0) and tags[i+1] and tags[i+1][0]=='G75'
                        hits['all']+=1;hits['then']+=int(bool(end))
                        for j in range(max(0,i-17),i):
                            if tags[j]!=milk:continue
                            gaps.append(dict(mode=mode,slants=a[0],distance=i-j-1,previous_line=int(j<len(previous)),after=side(U0,i+1),
                                before=addr(U0[j]),before_box=boxes(U0[j]),**location(u)))
                    for j in range(i):
                        b=tags[j]
                        if not b:continue
                        if (a in (U,W) and b==T) or (b in (U,W) and a==T):
                            near.append(dict(mode=mode,first=string(b),second=string(a),gap=i-j-1,prior=int(j<len(previous)),before=addr(U0[j]),**location(u)))
                    if s in (108,164):continue
                    bases[a]+=1
                    here=i-len(previous)
                    if here>0 and tags[i-1]==T:together[a,'right']+=1
                    if i+1<len(U0) and tags[i+1]==T:together[a,'left']+=1
                previous=batch
        counts.append(dict(mode=mode,**hits))
        for x in (U,W):
            for a,n in sorted(bases.items()):
                if len(a)==len(x) and .75*bases[x]<=n<=1.25*bases[x]:
                    rivals.append(dict(mode=mode,key=string(x),other=string(a),frequency=n,left=together[a,'left'],right=together[a,'right']))
    put('separation',gaps);put('bowl',counts);put('crossings',near);put('rivals',rivals)
def dosing(pp):
    dr,refs,texts=landmarks(pp)
    tag={r['property']:r for r in rows(HERE/'properties.tsv')}
    locations=[];table=[];chosen=[]
    subset='F036 H040 H132 F053 H001 F035 F069 F082 F098 F109 F112 H105 H119 F065 F160'.split()
    for mode in ['index','trial','line']:
        by={}
        for place,ll in texts.items():
            n=Counter()
            for l in ll:
                cuts=list(units([l],mode))
                head={id(u[0]) for u in cuts}
                tail={id(u[-1]) for u in cuts}
                v=word(l)
                for k,t in doses.items():
                    for i in span(v,t):
                        z=l[i:i+len(t)]
                        if mode!='line' and (id(z[0]) not in head or id(z[-1]) not in tail):continue
                        if clean(z):n[k]+=1
                        locations.append(dict(mode=mode,place=place,name=k,ok=int(clean(z)),**location(z)))
                for a,b in zip(l,l[1:]):
                    if a.base!='G13' or b.base!='G75':continue
                    if mode!='line' and (id(a) not in head or id(b) not in head):continue
                    if clean([a,b]):n[a.strict]+=1
                    locations.append(dict(mode=mode,place=place,name=a.strict,ok=int(clean([a,b])),**location([a,b])))
            flags={'tag '+k:tag[k].get(dr.get(place,{}).get('plant',''),'') for k in ('human milk','milk','nostrils')}
            by[place]=dict(mode=mode,place=place,**flags,**{k:n[k] for k in list(doses)+['G13.'+str(i) for i in range(6)]})
            table.append(by[place])
        for k in subset:
            for x in ([k] if k.startswith('H') else [k]+dr[k]['vessels'].split()+[dr[k]['context']]):
                chosen.append(dict(id=k,**by.get(x,dict(mode=mode,place=x,milk='missing'))))
    put('ear-tests',chosen);put('ear',table);put('ear-ink',locations)
if __name__=='__main__':
    pp=pages()
    order(pp);dosing(pp)
